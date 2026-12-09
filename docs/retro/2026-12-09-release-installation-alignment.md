# Task retrospective — Release installation and source capability alignment

Internal maintenance record, separate from reader-facing research reports.

- Date (Asia/Taipei): 2026-12-09
- Task: align installation and discovery examples with the published release and supported source channels.

## Challenge and resolution

The installation overview still described a future first release while a packaged version was already available. Its default discovery example also required video and social-platform evidence that the bundled provider does not enable. The README now leads with the release ZIP and its checksum, keeps source installation as a developer option, and separates managed-web discovery from advanced source requirements.

## Decisions

Documentation changes leave the published tag and assets intact. The changelog dates the released version and separates subsequent documentation work under Unreleased. Maintenance instructions require a new version for future packaged releases. Existing source-access rules remain authoritative; examples do not add channels, dependencies or implicit installation consent.

## Tools and evidence

Python standard-library ZIP, checksum and temporary-directory checks verified the existing published archive, complete package layout, notices and destination paths containing spaces. The README source-copy shell block was exercised with only its destination redirected, including existing-directory and dangling-symlink cases. Detailed receipts remain in ignored local maintenance storage. Existing unittest, package-validation and generated-file checks cover the local package; no new host discovery or live research compatibility claim follows from them.

## Reusable learning

- Treat release publication as a trigger to review installation copy, changelog status and generated navigation, not only uploaded assets.
- Keep the first runnable example within the default provider's supported scope; label additional tool requirements before advanced examples.
- Recommend these checks within existing release-maintenance guidance rather than creating another skill or duplicating research rules. No global skill or configuration was changed.
