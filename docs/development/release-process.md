# Release & Packaging Process

Fakex uses SemVer. The package metadata and package version must match. Current development version is 0.2.1; a version string alone is not publication or production acceptance evidence.

## Qualification (non-publishing)

The production-qualification workflow runs on PRs and main pushes. It builds a wheel and source distribution with constrained build tools, verifies source bytes and metadata, checks artifacts with Twine, records SHA-256 and Git identity, installs both packages in fresh Windows/Linux/macOS Python 3.10–3.12 environments, and audits actual dependency inventories. Provider availability is checked separately. Original CI still runs all regression tests. No publication secrets or write permissions are used.

For formal final qualification, dispatch the workflow on main with the exact accepted SHA. Record the completed run and artifact evidence. A failure or missing mandatory gate prevents release.

## Publication (separate explicit approval required)

Tag pushes no longer publish automatically. After formal production acceptance and separate release approval, the release workflow must be explicitly dispatched on the matching version tag with the accepted SHA, successful final qualification run ID, and exact confirmation `PUBLISH_FAKEX`. The preflight checks the tag, current main, successful explicitly dispatched qualification, provenance and distribution SHA-256. It downloads the qualified artifacts rather than rebuilding them. Only after preflight does the release environment permit PyPI upload and GitHub Release creation. Repository administrators must configure appropriate environment protections and credentials.

Do not tag, dispatch publication, or publish artifacts during qualification.
