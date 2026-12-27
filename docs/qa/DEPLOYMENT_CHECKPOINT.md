# Commercial deployment checkpoint — 27 December 2026

**Status: engineering checkpoint prepared for owner review. Production NO-GO.**

## Baselines and scope
- Portfolio main remains 1c700e98b02255e71b4b2c792b90c1f07cf13b60.
- Commercial validated application source is aef69b2023915852b1eb4c628377a795a25f2f66.
- Draft PR #10 remains separate from portfolio main.
- Source-only deployment files and this documentation are prepared for review.
  No application runtime code, migrations or QA tests were changed in this checkpoint.
- Private binaries, test backups, keys, credentials and evidence ZIP payloads
  remain outside Git. Their SHA256 values identify the locally retained evidence.

## Verified technical evidence
- Alpine app: Python 3.14.11, 22 pinned runtime packages, five native/platform
  wheel hash changes compared to the Debian wheel lock; one build-tool wheel.
  Initial scan, functional checks and actual strict TLS integrated regression passed.
- PostgreSQL: separate non-root image runs as UID/GID 70, limited application DB
  role, strict verify-full client TLS and four negative controls.
- Nginx: isolated web/backend networks and loopback-only service binding,
  non-root app and proxy, read-only app/proxy filesystems, HTTPS TLS 1.3,
  static serving and CSRF controls, private media not publicly served.
- 05G.6 and 05H.2 each reported 194/194 executions (95 SQLite, 99 PostgreSQL,
  including 95 shared cases). These are repeated executions, not 388 distinct
  tests or an additional full 125-case manual regression. No browser demo.
- 05H.1: private release kit, 207 files and 253274152 bytes; three exact scanned
  image archives, 23 exact wheels and six evidence archives.
- 05H.2: local reusable Compose template and canonical HTTPS origin on actual
  loopback port, durable fictional PostgreSQL custom-format dump and media ZIP,
  separate logical restore database and media volume, 35 table counts and
  chosen relational records/amounts, three media files restored and rehashed,
  application restart and source data preservation. Resources cleaned.
  This was not a full-host disaster recovery, real data backup or scheduled backup.

## Vulnerability status
Earlier Trivy 0.77.0 operational-image scans initially reported 1131 findings
across the original app, PostgreSQL and Nginx, versus one Medium finding in
the final selected images. Counts describe those scans, not risk elimination.
The single remaining finding was Pillow CVE-2026-137940, with no fix listed in
that scan; status OPEN, no risk acceptance claimed. Zero Critical/High findings
were reported for those three exact candidates. Images were not rescanned
during 05G.6 / 05H.1 / 05H.2 or this review. A new build must be rescanned.
The non-root PostgreSQL final filesystem excludes gosu, but its parent
layer remains; full lower-layer audit and image secret scanning remain open.
The native OS packages are upgraded from signed repositories during build:
bit-reproducible rebuild has not been established. Exact image archival is not
a fresh-host load test. See deploy/staging/image-lock.json for identities.

## Evidence fingerprints
- 05G.1: a7c9a603ae59e7d0d075e52586acce8f1b6266e2e9f24d56ae6b60cefbb2906c
- 05G.2: 0e78ebc871735556389b71e7fb962bc6fbc00112447fea4846bf66c7366b2b0d
- 05G.3: 55b7bc7e8ca233b5bdcad7a470d57b57420e02c401e5575be958062a629da06e
- 05G.4: 081e8bcf3b58e539ca5b820e0af580c1fdf6254f7af5d8162c1354c51e2e66fc
- 05G.5: ceb584fa18f85aa216607974e036fae6480740832fc1a8bfd04ffc370f92a272
- 05G.6: 39a4108b8d9d717767ec98ce4ef917d1ac2111a091438443ffbfc3a486f58081
- 05H.1 SHA256SUMS.txt: eec9e908ecbcddbe3adc3736d467283cdba40fd50d2d429708b12988b23eddfa
- 05H.1 image-lock.json: 4f15a179e750fd1ec1550334fc4f3dfc0a110ceaf98b6e9b8128e96309394c8e
- 05H.2 evidence ZIP: 30688589a77f0505a8db700851d84976dfd87a247dba61c65ed6fcb8e124ef9c
- 05H.2 SHA256SUMS.txt: 625fa904e8b2444a0964d0c0fb6cd5e2c3f1c118cf50d03c28058e6e786c50ff

## Outstanding release gates
1. Portable staging provisioning/teardown and fresh-host image load validation.
2. Encrypted/offsite scheduled backup policy, retention, recovery drill RPO/RTO.
3. Production domain, TLS lifecycle, logging, monitoring, rate limits, egress,
   production secrets, database operations and media access policy.
4. Real provider test-mode Stripe checkout/signature/webhook reconciliation and
   real sandbox SMTP; OAuth integrations where required. No live payments.
5. Current vulnerability and secret scanning, dependency and lower-layer risk
   evaluation; no waiver without owner review. HSTS subdomains/preload deferred.
6. Asset and third-party license clearance, GDPR/commercial documentation,
   allergens, historical personal email privacy exposure, customer/admin manuals
   and support terms. No historic Git rewrite or licensing clearance claimed.

Decision: engineering checkpoint prepared for review; local staging QA passed
for exact tested images. No unrestricted production release, merge, or public
deployment is authorized by this document.
