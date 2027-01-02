# Changelog

All notable changes to Meshive are documented in this file. Releases follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Security

- Require Pillow 13.1.0 or later within the 13.x series to fix
  CVE-2026-137940 (GHSA-rr9w-vmjp-9cg9). Remove the temporary backend audit
  exception and restore the unrestricted `pip-audit` check.

## [1.11.3] - 2026-12-24

### Security

- Update the locked Vite build dependency from 8.3.5 to 8.4.5, including
  the security update in 8.4.4.
- Refresh available Debian runtime package upgrades on new container builds,
  retaining the pinned Python base image and existing distribution.
- Check Docker base image updates weekly through Dependabot.
- Scan both a freshly built candidate and the published stable image with
  Trivy; summarize and flag High/Critical findings with reported fixed versions
  without suppressing unfixed findings or failing builds solely on findings.
- Temporarily accept only the unfixed Pillow 13.0.0 finding CVE-2026-137940
  in the backend audit after verifying that Meshive does not use ImageMath;
  the exception expires on 2027-01-04 UTC and ceases to apply if a fixed
  version is reported or the affected API is referenced. All other findings
  remain blocking. Upgrade Pillow and remove the exception once a fix is available.

### Maintenance

- Raise the minimum Pydantic Settings version to 2.16.4.
- Update the frontend lockfile: Pinia 4.1.1, Vue 3.5.48, Vue Router 5.7.6,
  Playwright 1.66.1, Vite Vue plugin 6.1.2, and vue-tsc 3.4.4.

## [1.11.2] - 2026-12-15

### Security

- Document how to protect temporary catalogue link tokens from upstream
  reverse-proxy access logs, tracing, and external log exports.
- Clarify the high-entropy API token hashing design and its distinction from
  password hashing.

### Maintenance

- Validate installed Python runtime dependencies with `pip check` during
  container builds.

### CI

- Add isolated Gitleaks and Trivy scans for pull requests, main pushes,
  manual runs, and a weekly schedule.
- Scan all locally reachable Git history with a digest-pinned Gitleaks image;
  keep detailed findings out of public logs and exclude only two verified
  historical documentation-placeholder fingerprints.
- Report high and critical runtime image vulnerabilities without suppressing
  unfixed upstream findings or blocking builds on the initial Trivy baseline.

## [1.11.1] - 2026-12-14

### Security

- Require Pillow 13.0.0 or later within the 13.x series. The update fixes
  upstream image-processing vulnerabilities, including issues in JPEG
  decoding, PNG Exif parsing, and multi-frame image handling.
  [Pillow security release notes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html#security)

### Maintenance

- Migrated the container runtime, local development, and Python workflows to
  standard CPython 3.15.3. The backend still supports Python 3.12.
- Raised the minimum versions of google-re2 to 1.1.20261208 and pytest to 9.2.0.
- Updated the frontend lockfile, including Pinia, Vue, Vue Router, Playwright,
  the Vite Vue plugin, Vite, and vue-tsc.

### CI

- Updated the pinned setup-python, setup-node, and Docker login actions.
- Added a backend test job for Python 3.12, GHCR cleanup unit tests in pull
  request CI, and a check of the actual Python version in the built container.

## [1.11.0] - 2026-10-16

### Added

- Added short-lived, revocable Temporary Catalogue Links for read-only catalogue metadata access from clients that cannot send Bearer headers. Links inherit their owner's current permissions and source scopes on every request.

### Security

- Catalogue-link secrets are hash-only, shown once at creation, limited to 60 minutes, and accepted only by the dedicated share endpoints.

## [1.10.0] - 2026-10-16

### Added

- Added permission-controlled personal API tokens with password-confirmed
  self-service creation, configurable expiration from 1 minute through 365
  days, explicit non-expiring tokens, one-time secret display, and revocation.
- Added Bearer-token access to the existing catalogue APIs while preserving
  current role permissions and library-source scopes on every request.
- Added API-token creation and revocation audit events without storing or
  recording plaintext credentials.

### Security

- API tokens are stored only as SHA-256 hashes and cannot authenticate account,
  recovery, setup, browser-session, or token-management endpoints.
- Deactivation, forced password changes, permission changes, role changes,
  source-access changes, expiration, and revocation affect tokens immediately.

## [1.9.1] - 2026-10-16

### Added

- Added an animated particle network background with pointer and scroll
  interaction, responsive density, theme-aware colors, and reduced-motion
  support.
- Added a per-user preference to enable or disable the animated background.

### Changed

- Updated frontend, backend, and GitHub Actions dependencies.
- Backend CI now runs Ruff linting.

### Fixed

- Catalogue controls no longer wrap unnecessarily when expanded search is used
  on wider desktop viewports, while retaining responsive wrapping on smaller
  screens.
- Removed the obsolete public-registration notice from the login screen and
  corrected its spacing.
- Resolved the `source-map-js` security audit finding.

## [1.9.0] - 2026-09-20

### Added

- Source-derived model variants support comma-separated values, normalization,
  de-duplication, stable ordering, and deterministic replacement on rescan.
- Catalogue variant filtering includes source-scoped facet counts and remains
  part of URLs, navigation restoration, Saved Views, pagination, and infinite
  scrolling.

### Changed

- Model variants now use a relational multi-value representation with a
  lossless migration from the former single value. APIs expose canonical
  `variants[]` while retaining the legacy read-only `variant` alias.
- Catalogue controls support persistent ordering, grip-only drag and drop,
  reorder previews, per-filter resets, and compact default labels.
- Account settings can reset the catalogue layout and manage Saved View names
  and deletion; the catalogue remains focused on loading and saving views.

### Fixed

- Validation failures for roles, favorites, and metadata artwork consistently
  return HTTP 422 with the supported runtime dependency versions.

## [1.8.0] - 2026-09-19

### Added

- Personal Saved Catalogue Views let users create, load, rename, and delete
  reusable filter, source-scope, and sorting configurations.
- Catalogue action ordering and the choice between pagination and optional
  infinite scrolling are saved per user.
- Infinite scrolling keeps catalogue state when opening model details, restores
  the previous position on return, and provides automatic loading and a
  back-to-top control.

### Changed

- Catalogue navigation remains stable while changing filters, sorting, source
  scopes, and Saved Views; pagination continues to be available alongside
  infinite scrolling.
- Large infinite catalogues reduce offscreen rendering work, decode catalogue
  previews asynchronously, and avoid duplicate models while loading batches.

## [1.7.0] - 2026-09-17

### Added

- Stable Creator Profiles now resolve names through canonical IDs and aliases,
  preserving raw scanned creator values while keeping catalogue navigation stable.
- Creator Cards and profile metadata provide descriptions, artwork, links, and
  profile-bound favorites.
- Metadata managers can rename creators, maintain aliases, and preview and
  reverse Creator merges without losing model assignments.

### Security

- Creator profiles, counts, artwork, metadata operations, merges, and audit
  entries respect source scoping and existing permissions.

## [1.6.3] - 2026-09-09

### Changed

- Catalogue controls now integrate model count, selection mode, and bulk
  actions in one stable toolbar, while filter menus remain overlay popovers.
- Model detail pages now provide the same global navigation menu as the rest of
  Meshive.

### Fixed

- Adding or removing model tags no longer resets the selected gallery image,
  lightbox, scroll position, or catalogue navigation context.

### Maintenance

- Added guarded cleanup for old GHCR development images while preserving
  protected image tags and their referenced OCI manifests.

## [1.6.2] - 2026-09-07

### Changed

- Simplified the Docker Compose deployment examples by relying on Meshive's
  built-in configuration defaults.
- Consolidated advanced runtime configuration documentation and removed
  duplicated default settings from standard deployments.
- Kept the hardened container, PUID/PGID permission handling, and
  standalone/Traefik security behaviour unchanged.

### Fixed

- Migrated restored databases to the current schema before current-schema
  restore audit logic runs.
- Corrected Alembic configuration lookup for restores in the packaged Docker image.
- Finalized failed restore results without leaving a restart-loop restore marker.
- Reconciled available backup records with files in the configured backup directory.

## [1.6.1] - 2026-09-06
### Changed
- Removed catalogue tag N+1 queries and moved model navigation fully into SQL.
- Hardened frontend requests against stale responses.
- Added lazy, paginated archive browsing with server-side search.
- Reduced canonical tag-assignment evaluation write overhead with bounded batches.

## [1.6.0] - 2026-09-06
### Added
- Role-based access control with system and custom roles, granular permissions,
  and all-sources or explicit source-scoped access.
- Administration for library sources, manual and scheduled scan control, and
  targeted model rescans and archive-image rebuilds within the granted scope.
- An all-sources audit log with action, actor, and time-range filters plus a
  capped CSV export.
- Audit events for successful administration, source, scan, backup and restore,
  metadata and tag, and direct model-maintenance actions.
- Canonical tag-assignment rules with preview and re-evaluation support.

### Security
- Library source files and folders remain read-only: Meshive never changes,
  renames, moves, deletes, or extracts files into a configured source.
- Audit records have unlimited retention in this release. There is no automatic
  audit cleanup and no audit-event deletion feature.
- Administrators cannot revoke another user's sessions; consequently no audit
  event exists for that unavailable operation.

## [1.5.2] - 2026-09-03
### Changed
- Updated the Pillow and pydantic-settings production dependency ranges.
- Updated the compatible Vue, Pinia, Vue Router, Vite, and Vue TypeScript tooling dependencies.
### CI
- Updated the pinned Docker Buildx setup action.

## [1.5.1] - 2026-09-02
### Fixed
- Added the finalizing scan phase so final catalogue work is reported accurately.
- Corrected diagnostics for readable but read-only storage paths.
### Changed
- Made Smart Scan the default manual mode for configured sources while retaining Incremental Scan as an explicit option.
- Expanded Playwright UI regression coverage and made it a required CI check.

## [1.5.0] - 2026-09-01
### Added
- Single-pass source discovery, explicit live scan phases, and Smart Scan for unchanged healthy models.
- Lightweight, admin-only diagnostics without recursive storage traversal.
- Playwright frontend regression-test foundation and E2E documentation.
### Changed
- Reduced redundant scan-progress writes and fixed pending scan cancellation timestamps.

## [1.4.1] - 2026-08-31
### Fixed
- Scheduled scan evaluation failures are now logged without stopping the scheduler.
- Invalid persisted scan timezones now produce one actionable warning per source and timezone.
- Corrected the documented default archive-image pixel limit to 100 megapixels.

## [1.4.0] - 2026-08-31
### Added
- Added administrator scan controls, live activity, statistics, and per-model scan issue history.
- Added batch model selection with queued rescan and picture-reset actions.
- Added archive-image reconciliation, gallery carousel navigation, and support for MPO archive images.
### Changed
- Archive-image selection is deterministic, bounded, and reports one aggregated administrator warning when valid candidates are skipped by configured safety limits.
- Container startup now checks mounted directory roots by default; recursive permission repair is an explicit one-time operation suitable for NFS-backed caches.
- Expanded scan-mode and archive-image cache reconciliation coverage for incremental, targeted, and full scans.
## [1.3.0] - 2026-08-10

### Added

- Added bounded extraction of selected JPEG, PNG, and WebP gallery images from
  7z, ZIP, and RAR archives. Derived WebP variants are stored only in the
  Meshive-managed cache; source libraries remain read-only.
- Added per-user drag-and-drop catalogue-filter ordering.
- Added previous and next navigation between model details while preserving the
  active catalogue search, filters, and sort order.

### Changed

- Catalogue controls now have refined keyboard and responsive behaviour,
  animated reordering, and non-wrapping filter labels.
- Removed unused source-default metadata. The incomplete-model status filter
  is now available to administrators only.
- Reduced the default maximum thumbnail size to 64 KiB and full archive-image
  gallery variant size to 384 KiB.

### Security

- Archive-image processing validates actual image content and applies bounded
  candidate, extraction, pixel, processing-time, and cache-output limits.

## [1.2.0] - 2026-08-02

### Added

- Added optional model variants with case-insensitive Variant, Version,
  Edition, Revision, Rev, and Ver identifiers in source name patterns.
- Added private per-user favorite lists for models, creators, franchises,
  series, collections, and tags, including catalogue links and unavailable-item
  handling.
- Added direct catalogue-category assignment from favorite lists, positive
  saved states with one-click removal, and multi-list management in the save
  dialog.
- Added Meshive-themed fallback artwork and administrator-managed custom WebP
  artwork for creators, franchises, and collections.
- Added administrator-managed automatic tag rules with case-insensitive
  archive-entry matching, independently tracked provenance, immediate
  re-evaluation, and scan-result statistics.

### Changed

- Renamed the Creator administration section to Metadata and combined creator
  links with catalogue artwork management.
- Existing tags can now be renamed and have their colour or description
  corrected without losing model assignments, folder rules, automatic rules,
  or favorite-list references.
- Tag descriptions are shown in a compact tooltip when a tag is hovered or
  focused with the keyboard.
- Unsaved model favorite buttons now provide a highlighted add state on hover
  and keyboard focus.

### Upgrade notes

- Startup automatically applies the model-variant, favorite-list, metadata
  artwork, and automatic-tagging migrations.
- Favorite lists are stored in Meshive's SQLite database and are included in
  regular database backups together with custom metadata artwork.
- Before upgrading, create and validate a backup. Meshive 1.1.0 must not be run
  against a migrated 1.2 database; restore the pre-upgrade backup before
  rolling back to the previous image.

## [1.1.0] - 2026-08-02

### Added

- Added exact model-name filtering, searchable filter menus, dependent facet
  values, on-demand full-text search, and expanded catalogue pagination.
- Added filter-aware links for model metadata and tags on detail pages while
  preserving catalogue state when navigating back.
- Added administrator-managed creator metadata with multiple typed links for
  websites, memberships, marketplaces, and custom destinations.
- Added a privacy-conscious active-session overview with individual revocation
  and an option to sign out all other sessions.
- Added optional verified email addresses and secure, rate-limited password
  recovery through configurable SMTP delivery.
- Added email-verification controls for users and administrators plus a secure
  container-side emergency password-reset command.

### Changed

- Stable container tags remain release-only, while successful builds from
  `main` publish the `edge` development tag.
- Improved responsive administration layouts and catalogue filter controls.
- Updated the pinned `pip-audit` development dependency to 2.10.1.

### Security

- Password-reset and email-verification tokens are single-use, expire, and are
  invalidated with affected sessions after sensitive account changes.
- Recovery requests return neutral responses and are rate limited to avoid
  account discovery and mail abuse.
- Database restores invalidate all sessions and outstanding action tokens.

### Upgrade notes

- Startup automatically applies the creator-link, session-metadata, and account
  recovery migrations.
- Before upgrading, create and validate a backup. Meshive 1.0.1 must not be run
  against the migrated 1.1 schema; restore the pre-upgrade database before
  rolling back to the previous image.

## [1.0.1] - 2026-08-01

### Changed

- Updated the FastAPI, Uvicorn, pydantic-settings, HTTPX, pytest, and
  pytest-cov dependency ranges.
- Updated the container build environments to Python 3.14 and Node.js 25.
- Updated the pinned major versions of the GitHub Actions used by CI.
- Grouped routine Dependabot updates while continuing to monitor all update
  levels.

### CI

- Added complete pull-request validation, including the container build and a
  runtime health smoke test without publishing the test image.

## [1.0.0] - 2026-08-01

### Added

- Read-only indexing of multiple dynamically configured model-library sources.
- Configurable directory and model-name patterns with optional series values.
- Incremental and scheduled scans with a visible, serialised scan queue.
- 7z, ZIP, and RAR archive inspection without permanent extraction.
- Authenticated gallery, FTS5 search, dependent filters, sorting, and model
  detail pages with image galleries and collapsible archive trees.
- Direct and inherited tags managed by administrators.
- Range-capable archive downloads and multi-archive bundle downloads.
- Local administrator and user management, mandatory initial passwords, and
  self-service account settings.
- Manual and scheduled SQLite backup archives, retention, validation, and
  guarded web-based restore with pre-restore safety backups.
- Token-protected first-run administrator setup and CLI bootstrap fallback.
- Standalone and Traefik Docker Compose examples with operating guides.

### Security

- Argon2id password hashing and revocable server-side sessions.
- Login rate limiting with `429` and `Retry-After` responses.
- Cross-site request protection, restrictive response headers, and CSP.
- Configurable archive, restore, scan, and download resource limits.
- Read-only source mounts and a hardened read-only runtime container.
- Locked and audited dependencies, immutable CI action references, SBOMs, and
  build provenance for published container images.

### Operations

- SQLite schema migrations run automatically at container startup.
- Health endpoint reports the running application version.
- Stable release tags publish semantic container tags and a GitHub Release.

[Unreleased]: ../../compare/v1.11.3...HEAD
[1.11.3]: ../../compare/v1.11.2...v1.11.3
[1.11.2]: ../../compare/v1.11.1...v1.11.2
[1.11.1]: ../../compare/v1.11.0...v1.11.1
[1.11.0]: ../../compare/v1.10.0...v1.11.0
[1.10.0]: ../../compare/v1.9.1...v1.10.0
[1.9.1]: ../../compare/v1.9.0...v1.9.1
[1.9.0]: ../../compare/v1.8.0...v1.9.0
[1.8.0]: ../../compare/v1.7.0...v1.8.0
[1.7.0]: ../../compare/v1.6.3...v1.7.0
[1.6.3]: ../../compare/v1.6.2...v1.6.3
[1.6.2]: ../../compare/v1.6.1...v1.6.2
[1.6.1]: ../../compare/v1.6.0...v1.6.1
[1.6.0]: ../../compare/v1.5.2...v1.6.0
[1.5.2]: ../../compare/v1.5.1...v1.5.2
[1.5.1]: ../../compare/v1.5.0...v1.5.1
[1.5.0]: ../../compare/v1.4.1...v1.5.0
[1.4.1]: ../../compare/v1.4.0...v1.4.1
[1.4.0]: ../../compare/v1.3.0...v1.4.0
[1.3.0]: ../../compare/v1.2.0...v1.3.0
[1.2.0]: ../../compare/v1.1.0...v1.2.0
[1.1.0]: ../../compare/v1.0.1...v1.1.0
[1.0.1]: ../../compare/v1.0.0...v1.0.1
[1.0.0]: ../../releases/tag/v1.0.0
