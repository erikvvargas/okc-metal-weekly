# Changelog

All notable changes to OKC Metal Weekly will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.6.0] - 2026-11-29

### Added
- Monthly concert calendar editions with highlighted show dates.
- Monthly show, unique venue, and active show-day statistics.
- Monday–Sunday calendar week grouping with month-boundary clipping.
- Automatic next-month selection and explicit month selection.
- Monthly calendar cover and weekly show listing slides.
- Dedicated monthly output directories.
- Monthly PowerShell execution wrapper.
- Weekly and monthly generation modes in GitHub Actions.
- Automated tests for monthly date resolution, calendar grouping,
  statistics, filtering, and data consistency.

### Changed
- Extended the shared Jinja2 template to support monthly covers.
- Reused render-aware show pagination for monthly listings.
- Added configurable edition selection through the command line.
- Made GitHub Actions date inputs optional for automatic generation.
- Aligned GitHub Actions date resolution with America/Chicago.
- Updated README with architecture, setup, usage, and development roadmap.

### Security
- Added cleanup of temporary service account credentials after
  GitHub Actions generation.
- Passed workflow inputs through environment variables rather than
  interpolating them directly into shell commands.

### Compatibility
- Existing weekly generation remains the default behavior.
- Existing Google Sheets schemas and credentials remain supported.
- Existing visual configuration and assets are shared across editions.


## [0.5.0] - 2026-10-26

### Added
- Historical architecture documentation and ADR-0001.
- Automated pytest tests covering core data transformations.
- GitHub Actions CI for pushes and pull requests.
- Development dependency configuration.
- Support for optional show notations.
- Automatic pagination for Singles.

### Changed
- Improved date badge and notation placement.
- Extended the configurable publication window.

### Fixed
- Overlapping show notation labels.
- Singles overflowing a single slide.

## [0.4.0] - Historical release

### Added
- Configurable film grain, static texture, and vignette effects.
- Configurable image processing for the OKC background photograph.
- Distressed accent rules, rotated stamps, and venue labels.
- Distinct visual styling for Albums/EPs and Singles slides.
- Configurable color palettes and custom font support.

### Existing functionality
- Google Sheets integration for Shows and Releases.
- Python-based filtering and data preparation.
- Jinja2 HTML templates and Playwright PNG generation.
- PowerShell execution wrapper.
- GitHub Actions workflow for cloud-based generation.

### Notes
- Version 0.4.0 was tagged retrospectively at commit `33ff603`.
- Earlier development versions were not formally tagged.
- The v0.4 architecture will be documented separately.

[Unreleased]: https://github.com/erikvvargas/okc-metal-weekly/compare/v0.6.0...HEAD
[0.6.0]: https://github.com/erikvvargas/okc-metal-weekly/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/erikvvargas/okc-metal-weekly/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/erikvvargas/okc-metal-weekly/releases/tag/v0.4.0
