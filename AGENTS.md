# Agent Guidelines for `lin-community/awesome-lin`

For the full end-to-end Lin publishing and ecosystem workflow, install or read the [`lin-publish`](https://github.com/lin-community/skills/blob/main/skills/lin-publish/SKILL.md) skill (`npx skills add lin-community/skills`).

## Critical Rules for AI Agents

- **Publish first:** Reusable Lin libraries must be published and registered on [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) before adding them here.
- **Entry format:** Keep entries concise with no version numbers or download counts:
  ```markdown
  - [owner/name](https://github.com/owner/name) `(pkg)` — One-sentence description. `lin add owner/name`
  ```
  Scope tags: `(std)`, `(pkg)`, `(ffi)`, `(gen)`, `(tool)`.
- **FFI vs. Pure-Lin rule:** When adding an FFI binding package under `Available` with `(ffi)`, **keep the corresponding Pure-Lin target in the `Wanted` table** (do not delete it).
- **Bilingual sync:** Keep `README.md` and `README.zh-CN.md` synchronized, and update the top **Are We Ready Yet?** summary table when domain capabilities change.
- **Closing Wanted items:** When a PR fulfills a Wanted item (including pure-Lin requirements), move it out of the `Wanted` table and reference `Closes #<issue>` in the PR.
- **File encoding:** UTF-8 without BOM, LF (`\n`) line endings.
