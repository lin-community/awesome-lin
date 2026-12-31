# Contributing to Awesome Lin

[English](#how-to-add-an-entry) | [简体中文](#如何提交收录或认领)

---

## How to Add an Entry

1. **Publish first (for packages):** If you are adding a reusable Lin library, publish it to [`packages`](https://linlang-dev.github.io/packages/) first using `lin publish --dry-run` and `lin publish`.
2. **Check quality basics:** Your project should have a clear README, a license, and passing tests (`lin test`) where applicable.
3. **Keep entries concise:** Do not include version numbers or download counts (those live in `packages`). Format:
   ```markdown
   - [owner/name](https://github.com/owner/name) `(pkg)` — One-sentence description. `lin add owner/name`
   ```
4. **Open a PR:** Add your entry to `README.md` (and `README.zh-CN.md` if convenient). If it fulfills a **Wanted** item, move it out of the Wanted table and mention `Closes #<issue>` in the PR.

> **Using an AI coding assistant?** Install the [`lin-publish`](https://github.com/lin-community/skills/blob/main/skills/lin-publish/SKILL.md) skill (`npx skills add lin-community/skills`) so your agent follows the full `packages` + `awesome-lin` workflow automatically.

## How to Claim or Request a Wanted Item

- Open an issue using the **Wanted Package / Tool** template (or click **Open issue** next to an item in the README).
- Clearly describe the **MVP scope** (what 0.1 should do and what is out of scope), any reference API, and whether it is blocked by a missing compiler/`std` feature.
- To claim an open issue, comment with your repository link. Claims with no visible code or updates for **14 days** may be reopened for others.

### Co-Maintaining Packages or Building Alternatives

The Lin ecosystem is open to both collaborative maintenance and healthy competition. Contributors are welcome to:

- volunteer as a co-maintainer on an existing community repository via an issue;
- fork and adapt an existing package for specialized domain needs; or
- publish a brand-new, independent alternative directly to `linlang-dev/packages` and open a PR to list it here alongside existing options.

### `std` vs. Third-Party Packages

- **Third-party packages (`packages`)** are the default home for formats, protocol clients, database drivers, web routers, CLI helpers, and engine bindings.
- **Compiler / runtime / `std` additions** belong in [`linlang-dev/lin`](https://github.com/linlang-dev/lin).

---

## 如何提交收录或认领

1. **先发布包（若为可复用库）：** 请先通过 `lin publish --dry-run` 与 `lin publish` 将包收录到 [`packages`](https://linlang-dev.github.io/packages/)。
2. **基本质量要求：** 仓库应包含清晰的 README、开源协议，并在适用时提供可通过 `lin test` 的测试。
3. **保持条目精简：** 不要在清单中写版本号或下载量（这些以 `packages` 为准）。
4. **提 PR 更新清单：** 编辑 `README.md`（建议同步更新 `README.zh-CN.md`）。如果补全了某个「缺失 / 求补全」项，请将其从缺失表移至「已有」并在 PR 中关联 `Closes #<issue>`。
5. **认领规则：** 在对应 Issue 下留言并附上你的仓库链接即可认领；若 **14 天**内无可见代码或进展，可能会重新开放给其他贡献者。

### 协同维护已有包或发布独立替代品

Lin 社区鼓励协作共建与良性竞争，欢迎开发者：

- 在对应仓库提 Issue 申请加入协同维护；
- Fork 并针对特定业务场景扩展定制；或
- 直接独立开发更好的全新方案并发布到 `linlang-dev/packages`，提 PR 并列收录到本清单。

> **使用 AI 编程助手？** 可安装社区 [`lin-publish`](https://github.com/lin-community/skills/blob/main/skills/lin-publish/SKILL.md) 技能（`npx skills add lin-community/skills`），让 AI 自动遵循 `packages` 与 `awesome-lin` 的完整流程。
