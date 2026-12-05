# Contributing

Propose amendments through GitHub Issues. Describe the problem, rationale, proposed change and possible consequences. Exact wording is optional. Discuss openly; maintainers record decisions and rationale. Accepted amendments are implemented through reviewed pull requests referencing the issue and recorded in the changelog. No paid membership, certification or privileged commercial participation is required.

## Branching and releases

`main` is reserved for approved releases and exceptional publication maintenance. Prepare each next version on `prepare/vX.Y`. Implement amendments on explicitly named `amendment/<issue>-<description>` branches, and corrections or documentation on `fix/<description>` or `docs/<description>` branches. Merge reviewed changes into the preparation branch before merging an approved version into main. Tag each official version on main; published tags MUST NOT be moved.

GitHub Pages is deployed through GitHub Actions. Only official tagged versions are published, with the latest version at the site root and previous versions at permanent version-specific URLs.
