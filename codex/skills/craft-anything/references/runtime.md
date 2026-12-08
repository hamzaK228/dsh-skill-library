# Runtime and integration contract

Reviewed source: `storytold/craft-anything` at `402c97e6c71bcdccc6f2a4fdf08e97c0d1aa4846` (2026-12-08). These are documented interfaces, not local runtime test results. The repository is early alpha; prefer installed help over assuming the pinned source matches a binary.

## Discover before acting

When the executable is already installed, inspect:

```sh
craft-anything-cli --version
craft-anything-cli --help
craft-anything-cli commands
craft-anything-cli capabilities
```

Use `craft-anything-cli <command> --help` for the selected operation. MCP uses underscore tool IDs; CLI tool names use dashes. Discover actual argument schemas; do not invent payloads. Output defaults to JSON in the pinned CLI. Prefer `--output-format` for output selection because a tool may have its own unrelated `--format` option.

`--project <folder.cany>` persists investigation evidence and creates a missing folder; choose an authorized location. Generated rebuild projects have a separate project folder, with `craft.json`, `capture/`, `app/`, `checks/`, `investigation.cany/` and `inbox/`. Do not confuse the investigation path with the application being edited.

Choose `--clean-room` explicitly when only visible evidence is authorized. `--deep` permits reading original internals and conflicts with `--clean-room`. For inspection use discovered tools such as `core_targets_list`, `core_evidence_browse`, `core_unknowns_show` and the relevant target toolset. Evidence confidence and coverage are part of the result, not success guarantees.

## Rebuilding and MCP

The documented rebuild entrypoint is:

```sh
craft-anything-cli rebuild https://example.com "Recreate this website"
```

This starts an agent workflow, not a read-only preview. Inspect `rebuild --help` and establish the destination before using it. Source documentation includes `--project-folder`, `--existing edit`, `--continue-in` and `--rounds`; use only flags supported by the installed version. Model sign-in does not prove model entitlement, remaining quota or a free operation.

`craft-anything-cli mcp` serves MCP over stdin/stdout. `mcp --all-tools` exposes the current mode's permitted tools at startup; upstream uses it for Codex because its tool list does not refresh after enabling another toolset. Running a server or adding it to client config is separate setup work.

`craft-anything-cli setup` changes agent registrations/configuration and may install upstream instructions. Do not run it while installing this adapter. For authorized setup, inspect its actual diff and preserve existing tools, policies and this adapter. `doctor` diagnoses installation/registrations; it is not evidence of a completed rebuild.

Codex's own MCP tool approval and Craft Anything consent are separate checks. A standalone server without the app's project inbox can return `consent_required`. Report that dependency or use an authorized interactive app workflow; do not solve it by approving all tools or adding `--allow-run`, which grants broad permission for code-running tools. Upstream setup can write per-tool approvals, so review it before execution. Do not answer pending approval/inbox requests yourself.

The pinned Claude integration describes permission-prompt handling and narrower Clean room chat restrictions. Other agents retain their own permissions; Clean room is not an OS sandbox. The README reports Claude builder workflows as exercised and other agent/API paths as partly tested; Codex-specific documentation contains targeted fixture tests. Neither is proof of a working local authenticated Codex or Claude build.

## Optional installation prerequisites

The pinned Cargo workspace declares Rust 1.97+ and MIT OR Apache-2.0; desktop builds need platform libraries. Upstream documents separate desktop and CLI packages, signed-in coding agents for builds, and optional engines/providers. Read current upstream prerequisites before a separately approved installation. No binaries, dependencies, models, accounts, MCP registration or paid generation are supplied by these instruction files.
