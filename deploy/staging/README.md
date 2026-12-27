# Local-only staging template

These are source-only inputs from the verified 05H.2 staging pilot. The
Compose template uses the exact local image tags in image-lock.json, never
pulls images, publishes only loopback ports, and mounts private media only
in the app (not Nginx). There is no live mail/payment configuration.
The Nginx template contains two HTTPS-port markers; rendering it at port
53921 reproduces the exact tested Nginx file, byte for byte.

## Use
Use a dedicated non-repository directory and copy compose.json and
staging.env.example there. Render nginx.conf into the same directory using
the chosen unprivileged HTTPS port:
```powershell
python -I -B deploy/staging/render_nginx.py --https-port 53921 --output "EXTERNAL_STAGING_DIR/nginx.conf"
```
Ensure the environment file's HTTPS port matches both canonical settings in
the generated Nginx configuration; use a distinct unused loopback HTTP port.
The example leaves required credential, token and prefix fields empty. Do not
put real credentials in the repository. Generate new synthetic values and
separate unique project/volume names for every independent QA instance.
Before running any service, verify the local image config and rootfs layer
inventory against image-lock.json and trusted prior kit checksums.

This template assumes explicit pre-provisioning of six external empty volumes
(dbdata, dbtls, webtls, ca, static, media), a fresh fictional CA and PostgreSQL
and HTTPS hostname certificates, non-root ownership (DB UID/GID 70;
application/static/media UID/GID 10001; Nginx UID from the pinned image),
private key permissions, strict PostgreSQL TLS, a limited DB application role,
migration and collectstatic. The prior 05H.2 isolated launcher tested those
steps. That evidence launcher is specific to the earlier checkpoint and its
private artifacts; a portable standalone provisioning/teardown tool is still
needed. Do not run compose up using unprovisioned volumes or the blank example.

The historical pilot used a fictional pizza.test HTTPS host, strict CA and
hostname checks, and no global Windows hosts-file or trust-store updates.
Browser demonstration, independently provisioned host, actual test-mode Stripe,
external SMTP, durability across complete host loss and public deployment
remain out of scope. See docs/qa/DEPLOYMENT_CHECKPOINT.md.
