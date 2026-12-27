# Commercial deployment engineering candidate

This source-only checkpoint records the exact evaluated Alpine build recipe,
the hash-pinned Linux/amd64 wheels, the PostgreSQL non-root and Nginx recipes,
and reusable local-only staging configuration. The application runtime source
and the portfolio main branch are unchanged.

The actual privately archived candidate is from source commit aef69b2. The
private kit contains three image archives, 23 wheels and the verified QA
evidence. It is not in Git; do not commit, publish, or distribute it without
an explicit review. See docs/qa/DEPLOYMENT_CHECKPOINT.md.

## Build from committed source
The root Dockerfile requires the exact Alpine/musllinux wheels in wheelhouse/.
Do not install these packages into your normal host virtual environment. The
reviewed helper creates a new, external build context using Git-archived
committed runtime source and copies only the 23 pre-verified wheel files from
the trusted private 05H.1 kit; it will not include the local .env or database.

From the repository root, with Python 3.14 and the private kit available:
```powershell
python -I -B scripts/prepare_deployment_context.py --kit "PATH_TO_PRIVATE_RC_KIT" --output "NEW_EXTERNAL_BUILD_CONTEXT"
```

If you later build the prepared context on Linux/amd64 Docker, use a fresh,
unapproved review-only tag. Do not overwrite any approved image tag.
```powershell
docker build --platform linux/amd64 --no-cache --tag pizzashop-rebuild:review "NEW_EXTERNAL_BUILD_CONTEXT"
```
This command is not executed by the checkpoint. Package installation in the
dependency stage uses the offline wheelhouse and full hashes. Base image FROM
references are digest pinned; the signed Alpine repository upgrades can change
with time. The exact scanned image archive, not a new build, preserves the
tested content. A rebuild is a new image and must be rescanned and retested.

The PostgreSQL and Nginx Dockerfiles in their respective folders are the exact
evaluated recipe inputs, not active production services. The archived PostgreSQL
image runs as UID/GID 70 and no longer has gosu in the final filesystem; its
parent layer still contains the historical binary. Do not claim a full
historical-layer audit or a zero-vulnerability image.

## Staging
See deploy/staging/README.md. This is a local QA configuration, not a
turnkey public installer. No service is started by preparing this checkpoint.
No image archives, wheel binaries, credentials, private keys or backups belong
in Git. Production and public deployment remain NO-GO.
