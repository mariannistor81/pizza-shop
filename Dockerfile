# Linux/amd64 deployment image; exact Python QA image and wheel hashes.
# Production infrastructure (TLS, database, SMTP, payments) is validated separately.
FROM python@sha256:9d944bbbe74e157fd2489f44c5217fdf29c5edde90a11f1a99626570ae0ce193 AS patched-base
RUN apk upgrade --no-cache

FROM patched-base AS dependencies

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /build
COPY requirements-build-lock.txt requirements-deployment-lock.txt ./
COPY wheelhouse/ /wheelhouse/

RUN --network=none python -m venv /opt/build-tools \
    && /opt/build-tools/bin/python -m pip --isolated install \
        --no-index --find-links=/wheelhouse --no-cache-dir --disable-pip-version-check \
        --only-binary=:all: --no-deps --require-hashes --upgrade -r requirements-build-lock.txt \
    && python -m venv --without-pip /opt/venv \
    && /opt/build-tools/bin/python -m pip --isolated --python /opt/venv/bin/python install \
        --no-index --find-links=/wheelhouse --no-cache-dir --disable-pip-version-check \
        --only-binary=:all: --no-deps --require-hashes -r requirements-deployment-lock.txt \
    && /opt/build-tools/bin/python -m pip --isolated --python /opt/venv/bin/python check

FROM patched-base AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=pizzashop.settings_production \
    PATH="/opt/venv/bin:$PATH"

# Remove the base image's installer from the final filesystem; no package
# installation or bootstrapping is required when the application starts.
RUN python -m pip uninstall --yes pip \
    && rm -rf /usr/local/lib/python3.14/ensurepip \
    && addgroup -g 10001 pizzashop \
    && adduser -D -H -u 10001 -G pizzashop -s /sbin/nologin pizzashop \
    && mkdir -p /app /srv/pizzashop/staticfiles /srv/pizzashop/media \
    && chown 10001:10001 /srv/pizzashop/staticfiles /srv/pizzashop/media

COPY --from=dependencies /opt/venv /opt/venv
WORKDIR /app
COPY manage.py ./
COPY accounts/ accounts/
COPY cart/ cart/
COPY contact/ contact/
COPY order/ order/
COPY product/ product/
COPY pizzashop/ pizzashop/
COPY static/ static/
COPY templates/ templates/

USER 10001:10001
EXPOSE 8000

CMD ["gunicorn", "pizzashop.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--threads", "2", "--timeout", "30", "--worker-tmp-dir", "/tmp", "--access-logfile", "-", "--access-logformat", "%(m)s %(s)s %(L)s", "--error-logfile", "-"]
