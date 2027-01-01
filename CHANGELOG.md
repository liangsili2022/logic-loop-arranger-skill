# Changelog

All notable changes to this project will be documented here.

This project follows a lightweight changelog format while it is pre-1.0.

## Unreleased

### Added

- Producer prompt library for minimal intake, reference comparison, revision, chorus lift, and sparse topline-canvas prompts.
- Delivery-note templates for songwriting demos, producer collaboration, sync-bed cues, and stem review.
- Stem package examples with file names, section maps, and source-loop notes for four handoff contexts.
- Apple Loops energy-curve patterns for chorus lift, night-drive restraint, sync beds, trap-pop half-time, and singer-songwriter support beds.
- A revision example for an existing accompaniment, instead of only blank-page briefs.
- Formatting tests for brief field order, omitted references, and repeated delivery-note sections and stems.

### Fixed

- Delivery-note parsing no longer keeps a shared mutable list when `--section`, `--stem`, or `--note` is omitted.
- Brief and delivery-note helpers now reject blank required fields, collapse multiline values into one line, and create missing parent directories for `--out`.
- Default helper outputs and Python bytecode are ignored so local checks do not look like source changes.

## 0.2.0 - 2026-06-01

### Added

- Contribution guide, security policy, code of conduct, roadmap, and promotion guide.
- GitHub issue and pull request templates.
- CI workflow for Python compile checks and unit tests.
- Unit test coverage for the producer brief helper.
- Genre-specific example briefs for singer-songwriter, sync-bed, trap-pop, and upbeat pop/R&B accompaniment workflows.
- Repository metadata tests that verify expected OSS docs exist and stay linked from the README.
- Logic delivery notes helper for stem naming, section maps, import notes, and automation boundaries.
- Stem package checklist for aligned exports, naming, source loop references, arrangement maps, and Logic handoff checks.

### Changed

- Expanded README with project status, development checks, and maintainer links.
- Corrected the repository layout example to reflect the full local test suite.

## 0.1.0 - 2026-03-29

### Added

- Initial Codex skill for Logic Pro accompaniment workflows.
- Producer-intake workflow and arrangement references.
- Example creative briefs.
- Producer brief helper script.
