# Changelog

Records notable changes to the `aidlc-retro` skill. The format is based on [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/).

## [1.0.0]

### Added

- **Retro log writing** (`references/log.md`): called automatically by the Stop hook when the user corrects output of an aidlc skill. Writes silently to `{retro_dir}/{date}-{session}.yml`; each issue has `root_cause` (`project-pref` / `skill-gap` / `not-followed` / `one-off`), `target` and `status`.
- **Reflect** (`/aidlc:retro`): reads issues with `status: new`, updates `{perspective_dir}`, writes feedback for the plugin owner to `{retro_dir}/feedback.md` (with project data anonymized), marks them `applied` / `skipped` so they are not scanned again.
