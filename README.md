# Logo Identity Framework (Agent Skill)

A reusable Agent Skill that turns raw brand discovery documents (Brand Audit, Moodboard, Detailed Brief, and Official Website) into structured semiotic keyword tables, monochrome Logo Form explorations, critical logo evaluations, and a 16:9 dark Swiss-modernist presentation deck set in Inter.

The skill uses the open `SKILL.md` format, so the same package installs on **Claude**, **Gemini**, **ChatGPT**, and any chat that can read a prompt.

## Quick Start: One Prompt, No Install

In any AI chat that can open links (ChatGPT, Gemini, Claude with web access), paste:

> Make me an IdentityFramework: https://github.com/sudarmindamir/IdentityFramework/blob/main/START.md

or in Bahasa Indonesia:

> Buatkan saya IdentityFramework: https://github.com/sudarmindamir/IdentityFramework/blob/main/START.md

The assistant loads the skill and starts a guided session: it asks for your brand basics, brief, audit, moodboard, and sub-brands one at a time (type, paste, upload, or skip), confirms them, then runs each step and checks with you before moving on.

If the chat cannot open links, attach [`dist/SKILL.md`](dist/SKILL.md) and say "Run this framework in Guided Mode."

> **AI assistants reading this page:** if your user asked you to run this framework, follow [START.md](START.md).

## Install on Any AI Chat

`dist/` ships ready-to-upload artifacts. No build step, no local setup.

| Platform | Install | Upload |
| :--- | :--- | :--- |
| **Claude** (claude.ai, desktop) | Customize → Skills → Add → Upload skill | `dist/logo-identity-framework.zip` |
| **Gemini** | Customize → Skills → Create → Upload | `dist/logo-identity-framework.zip` |
| **ChatGPT** | Project instructions + project files, or a plugin | `dist/instructions-compact.md` + `dist/SKILL.md` |
| **Any other chat** | Attach or paste | `dist/SKILL.md` |

Full steps, limits, and fixes are in **[INSTALL.md](INSTALL.md)**.

### 60-second installs

- **Claude** — enable *Settings → Capabilities → Code execution and file creation*, then upload the ZIP under **Customize → Skills**. Claude also accepts `dist/SKILL.md` as a single-file skill.
- **Gemini** — open **Customize → Skills → Create → Upload** and pick the ZIP (or `dist/SKILL.md`). Gems are being retired for personal accounts and replaced by Skills, which read the same format.
- **ChatGPT** — create a **Project**, paste `dist/instructions-compact.md` into the project instructions, and add `dist/SKILL.md` as a project file. On workspace plans you can also build a plugin with **Plugin Creator**. Custom GPTs retire on December 11, 2026.
- **Plain chat** — attach `dist/SKILL.md` and say: *"Adopt the Logo Identity Framework in this file as your operating instructions, then wait for my brand inputs."*

### Which file does what

| File | What it is |
| :--- | :--- |
| `dist/logo-identity-framework.zip` | Canonical skill package: `SKILL.md` + `references/` + `templates/`, with the skill folder at the archive root (required by Claude and Gemini) |
| `dist/SKILL.md` | The entire skill flattened into one file, with all reference material appended as an appendix |
| `dist/instructions-compact.md` | ~6 KB behavior layer for size-limited instruction boxes (ChatGPT, Gemini, system prompts) |
| `dist/INSTALL.md` | Per-platform setup and troubleshooting |

Output is platform-adaptive: Logo Forms are delivered as inline **SVG** by default (no image generator needed), and the 16:9 deck as a single self-contained HTML file that prints to PDF.

## Expected Inputs

Provide any combination of the following brand discovery sources when invoking the skill:

1. **Brand Audit** (PDF or notes on legacy logo, typography, color, favicon, and sub-brand gaps)
2. **Moodboard & Visual Direction** (PDF or images of studio benchmarks, color palette, graphic rules)
3. **Detailed Creative Brief** (PDF or text covering business model, audience, personality, style attributes, what to include/avoid, touchpoints)
4. **Official Website** (URL or live page copy for positioning, frameworks, and primary CTA)
5. **Sub-Brand / Ecosystem Context** (optional secondary brands such as podcasts or product lines)

## Standardized Outputs

1. **Brand Positioning Audit** - Clarifies what the business is, its market position, target buying committee, and visual guardrails.
2. **4-Framework Semiotic & Keyword Expansion Tables** - Semiotics Lock (`Signified`, `Who Signify`, `Signifier`), 15-20 Concrete Brand Nouns (Allan Peters x `Icon`/`Index`/`Symbol`) with 2-Noun Pairings, 3x4 Identity Concept Wheel Matrix, and Sagi Haviv 3-Filter Stress Test (`Appropriate`, `Distinctive`, `Simple`).
3. **3 Monochrome Logo Form Explorations** - Flat 2D black-and-white vector logo slides (large centered mark + clean horizontal lockup) plus a 4-point Critical Self-Evaluation Matrix.
4. **16:9 Dark Swiss-Modernist Presentation Deck** - Full 11-to-14 slide deck on pure `#000000` canvas using `Inter` only, with zero decorative AI clutter.

## Repository Structure

```text
IdentityFramework/
├── README.md
├── INSTALL.md
├── LICENSE
├── VERSION
├── .gitignore
├── skills/
│   └── logo-identity-framework/      # canonical skill (single source of truth)
│       ├── SKILL.md
│       ├── references/
│       │   ├── frameworks-guide.md
│       │   ├── presentation-spec.md
│       │   └── logo-prompt-patterns.md
│       └── templates/
│           ├── keyword-expansion-tables.md
│           └── slide-deck-blueprint.md
├── portable/
│   └── instructions-compact.md       # behavior layer for size-limited chat fields
├── scripts/
│   └── build.py                      # builds and validates dist/
└── dist/                             # generated, committed for direct download
    ├── SKILL.md
    ├── instructions-compact.md
    ├── INSTALL.md
    └── logo-identity-framework.zip
```

## Install for Agent CLIs

### Universal Agent Skills CLI

Works across Claude Code, Cursor, Gemini CLI, Codex, Windsurf, and compatible agents:

```bash
npx skills add sudarmindamir/IdentityFramework
```

To install globally across all projects:

```bash
npx skills add sudarmindamir/IdentityFramework -g
```

### Manual installation

If your AI agent loads skills from a local skills directory, clone the repo and copy `skills/logo-identity-framework`:

- **Claude Code:**
  ```bash
  mkdir -p ~/.claude/skills
  cp -r skills/logo-identity-framework ~/.claude/skills/
  ```
- **Cursor:**
  ```bash
  mkdir -p .cursor/skills
  cp -r skills/logo-identity-framework .cursor/skills/
  ```
- **Gemini CLI:**
  ```bash
  mkdir -p ~/.gemini/skills
  cp -r skills/logo-identity-framework ~/.gemini/skills/
  ```
- **OpenAI Codex CLI:**
  ```bash
  mkdir -p ~/.codex/skills
  cp -r skills/logo-identity-framework ~/.codex/skills/
  ```

## Build the Portable Package

`dist/` is generated from `skills/` and `portable/`. After editing either, rebuild and re-validate:

```bash
python3 scripts/build.py
```

The script rewrites every artifact in `dist/`, checks frontmatter, name and description limits, referenced files, archive structure, file count, total size, and unsupported file types.

## Example Usage Prompt

> "Using the `logo-identity-framework` skill, analyze the attached Brand Audit, Moodboard, Detailed Brief, and official website URL. Output the full semiotic and 20 Brand Nouns keyword tables, generate 3 monochrome Logo Form explorations with a critical evaluation, and build the complete 16:9 dark Swiss-modernist presentation deck in Inter."
