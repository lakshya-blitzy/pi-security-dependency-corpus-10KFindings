# PI Security Dependency-Heavy Calibration Corpus

QA-only repository for calibrating Proactive Insights Security with a small number of dependency manifests and source-code fixtures.

## Important
- This is a calibration corpus, **not a guaranteed 10,000-finding corpus**.
- Output depends on scanner version, enabled analyzers, vulnerability database, package resolution, deduplication, and supported manifest formats.
- Advisories, unique findings, Blitzy-discovered findings, and remediation groups are different metrics.
- Do not install, execute, deploy, or expose these intentionally outdated/insecure fixtures.

## Layout
- `dependencies/python/requirements.txt`: old Python package pins, including Django 2.2.0 and PyYAML 5.1.
- `dependencies/node/package.json`: old Node package versions.
- `dependencies/ruby/Gemfile`: old Ruby package versions.
- `dependencies/go/go.mod`: old Go module versions.
- `security_fixtures/python/`: compact source fixtures with multiple distinct static-analysis patterns.
- `scripts/inventory.py`: inventories files and manifest entries without installing dependencies.

## Validation
1. Push this directory as one repository and onboard its default branch in staging.
2. Run Proactive Insights Security.
3. Record advisories, unique findings, Blitzy-discovered findings, remediation groups, scan duration, and analyzer errors.
4. Confirm which manifest formats the configured scanner recognizes before expanding them.
5. Scale based on measured output. Prefer additional distinct vulnerable package/version pairs over duplicate entries.

## Safety
Static scanning only. Do not install dependencies, run fixture code, deploy it, or expose it to a network.
