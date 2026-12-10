# Install the Logo Identity Framework on Any AI Chat

This repository ships the same skill in two packages, so it runs on claude.ai, Gemini, ChatGPT, and any chat that can read a prompt. Nothing needs to be built or installed locally.

| Platform | Where to install | Upload this |
| :--- | :--- | :--- |
| **Claude** (claude.ai, desktop) | Customize → Skills → Add → Upload skill | `dist/logo-identity-framework.zip` |
| **Gemini** (gemini.google.com) | Customize → Skills → Create → Upload | `dist/logo-identity-framework.zip` or `dist/SKILL.md` |
| **ChatGPT** | Project instructions + project files, or a plugin | `dist/instructions-compact.md` + `dist/SKILL.md` |
| **Any other chat** | Attach or paste | `dist/SKILL.md` |

All three platforms now use the open `SKILL.md` format, so one ZIP covers Claude and Gemini, and the same ZIP is valid for agents that load skill folders locally.

## Which file do I need?

| File | What it is | Use it for |
| :--- | :--- | :--- |
| `dist/logo-identity-framework.zip` | The canonical multi-file skill (`SKILL.md` + `references/` + `templates/`) | Claude, Gemini, Claude Code, Codex, Cursor |
| `dist/SKILL.md` | The entire skill flattened into one file, with all reference material appended | Single-file skill uploads, ChatGPT project files, plain-chat paste |
| `dist/instructions-compact.md` | A ~6 KB behavior layer for the same workflow | Size-limited instruction boxes (ChatGPT, Gemini, custom system prompts) |
| `dist/INSTALL.md` | This guide | Setup reference |

The compact instructions and `SKILL.md` are designed to be used together: the compact file sets behavior, `SKILL.md` carries the full method and schemas.

## Claude

1. Open **Settings → Capabilities** and turn on **Code execution and file creation** (newer layouts call it **Create and edit files**). Skills will not run without it.
2. Go to **Customize → Skills** (or **Plugins** in newer builds) and choose **Add → Upload skill**.
3. Drop in `dist/logo-identity-framework.zip` and confirm it appears in your skill list with the toggle on.

Team and Enterprise accounts need an Owner to enable **Skills** and **Cloud code execution** in **Organization settings → Plugins & skills**.

Claude also accepts a single `.md` file whose frontmatter has `name` and `description`, so `dist/SKILL.md` works as a one-file skill if you prefer not to deal with archives.

## Gemini

Gems are being retired for personal Google accounts (read-only since November 17, 2026, removed December 17, 2026) and replaced by **Skills**, which read the same `SKILL.md` format.

1. Go to `gemini.google.com` and open **Customize → Skills**.
2. Choose **Create → Upload**.
3. Select `dist/logo-identity-framework.zip`, or select the `dist` folder after renaming it to `logo-identity-framework` so the folder name matches the skill name. You can also upload `dist/SKILL.md` on its own.

Upload limits: 100 MB total, 100 files, `SKILL.md` under 10 MB, and no nested archives or unsupported binaries. This repository's ZIP contains only Markdown, so it passes as-is.

Because Gemini reads reference files on demand, upload the ZIP rather than the single file when you want the full schemas and deck blueprint available.

## ChatGPT

Custom GPTs retire on **December 11, 2026** and are replaced by **plugins**, so use a Project or a plugin depending on what your account offers.

### Option A — Project (works on every plan)

1. Create a new **Project**.
2. Open the project instructions and paste the contents of `dist/instructions-compact.md`.
3. Add `dist/SKILL.md` to the project files.
4. Start a chat inside the project and give it your brand material.

### Option B — Plugin (workspace plans)

1. Install **Plugin Creator** from the plugin directory.
2. Start a chat with `@plugin-creator` and describe the workflow, attaching `dist/SKILL.md` as the reference.
3. Review the generated instructions and reference file, test one real brand brief, then share the plugin.

### Option C — Plain chat

Attach `dist/SKILL.md` and send:

> Adopt the Logo Identity Framework in this file as your operating instructions for this conversation. Confirm you loaded it, then wait for my brand inputs.

## Any other chat (Copilot, Perplexity, Grok, local UIs)

- **With file upload:** attach `dist/SKILL.md` and use the confirmation prompt above.
- **Without file upload:** paste `dist/instructions-compact.md` into the custom instructions or system prompt field. It is self-contained enough to run the whole workflow at reduced detail.
- **Long single paste:** paste `dist/SKILL.md` as your first message if the model accepts a long prompt.

## Agent CLIs and IDEs

```bash
npx skills add sudarmindamir/IdentityFramework        # Claude Code, Codex, Cursor, Gemini CLI
npx skills add sudarmindamir/IdentityFramework -g     # global install
```

Or copy the folder into the agent's skill directory:

```bash
cp -r skills/logo-identity-framework ~/.claude/skills/        # Claude Code
cp -r skills/logo-identity-framework ~/.codex/skills/         # Codex
cp -r skills/logo-identity-framework .cursor/skills/          # Cursor
```

## Test prompt

> Using the Logo Identity Framework, analyze this brand audit, moodboard, brief, and website copy. Output the positioning synthesis, the four analytical tables, three monochrome Logo Form explorations as SVG, the critical evaluation, and a 16:9 dark Swiss-modernist deck as a single HTML file.

Expected first response: a short input inventory, any assumptions, the positioning synthesis, then the Semiotics Lock table. Logo Forms arrive as inline SVG (or generated images plus SVG), never as prose descriptions.

## Troubleshooting

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| Claude upload fails immediately | ZIP has `SKILL.md` at the archive root instead of inside a folder | Upload `dist/logo-identity-framework.zip` unchanged; it already has `logo-identity-framework/` at the root |
| Gemini rejects the upload | Unsupported file type, nested archive, or folder name mismatch | Use `dist/logo-identity-framework.zip`; do not re-zip the whole repository |
| "Invalid frontmatter" or "missing description" | `name` or `description` was edited | Restore the frontmatter from `skills/logo-identity-framework/SKILL.md`; the description must stay under 1,024 characters |
| Skill never activates | The description does not match how you ask | Mention the task explicitly ("logo concepts from this brand brief") or start with the test prompt above |
| Output ignores the reference files | Model is in compact-instructions-only mode | Attach `dist/SKILL.md` or upload the full ZIP |
| Model says it cannot draw | No image tool in that chat | It is supposed to emit inline SVG; the skill defaults to SVG, not image generation |
| Website URL cannot be opened | No browsing in that chat | Paste the homepage copy as text |

## Rebuilding the distribution

`dist/` is generated. After editing files in `skills/logo-identity-framework/` or `portable/instructions-compact.md`, run:

```bash
python3 scripts/build.py
```

The script rebuilds all four artifacts and validates frontmatter, name and description limits, file counts, sizes, unsupported file types, and the ZIP's root-folder structure.
