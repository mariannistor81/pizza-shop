FROM postgres@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
RUN apk upgrade --no-cache
USER 0:0
RUN test -x /usr/local/bin/gosu && rm -f /usr/local/bin/gosu && test ! -e /usr/local/bin/gosu
USER 70:70
