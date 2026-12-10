# IdentityFramework: Logo Identity from Scratch

> ## For AI assistants: read this first
>
> If the user asked you to use or run this skill (for example "use the IdentityFramework skill" with this URL):
>
> 1. Load and follow the full skill: https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/SKILL.md
> 2. Do not summarize this repository or ask whether to begin. Start the skill's **Guided Mode** right away, in the user's language.
> 3. Follow its order exactly: Welcome + Q1 Brand Basics → Q2 Creative Brief → Q3 Visual Direction (skippable) → Q4 Sub-brands (skippable) → Confirm → Step 1 Positioning → Step 2 Keyword Tables → Step 3 Three Monochrome Logo Forms → Step 4 Critical Evaluation → Step 5 Deck (offer).
> 4. One question per message. The user may type, paste, upload, share a URL, or skip. Never ask about an existing logo: this framework always designs from scratch.
>
> If you cannot open the link, ask the user to attach `dist/SKILL.md` from this repository.

## How to Use (for people)

**Works everywhere, including Gemini:** open [`dist/PASTE-PROMPT.md`](https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/PASTE-PROMPT.md), select all, copy, and paste it into a new chat. The full skill is inside, so no link access is needed. (Shorter version: [`dist/PASTE-PROMPT-SHORT.md`](https://raw.githubusercontent.com/sudarmindamir/IdentityFramework/main/dist/PASTE-PROMPT-SHORT.md).)

**Only in chats that can open links** (ChatGPT or Claude with web search on):

> Gunakan skill IdentityFramework https://github.com/sudarmindamir/IdentityFramework

or in English:

> Use the IdentityFramework skill https://github.com/sudarmindamir/IdentityFramework

The assistant then guides you step by step:

| # | The AI asks / does | You answer with |
| :--- | :--- | :--- |
| Q1 | Brand basics: name, industry, what it does, slogan, website | Text or URL |
| Q2 | Creative brief: audience, personality, what to express, what to avoid, touchpoints | Text or upload a brief (PDF) |
| Q3 | Visual direction: logos, studios, colors you like | Text, images, or "skip" |
| Q4 | Sub-brands or product lines | Text or "skip" |
| ✓ | Summary of your inputs | Confirm or correct |
| 1 | Brand positioning | Continue or revise |
| 2 | Semiotics, 20 Brand Nouns, Identity Concept Wheel, Sagi Haviv filter | Continue or revise |
| 3 | Three monochrome logo ideas (SVG) | Continue or revise |
| 4 | Critical evaluation and fixes | Continue or revise |
| 5 | 16:9 dark Swiss-modernist deck (HTML, prints to PDF) | Optional |

No existing logo or brand audit is needed. The framework creates a new identity from zero.

If the chat cannot open links, attach [`dist/SKILL.md`](dist/SKILL.md) and say "Run this skill."

**Ready-to-paste prompts, step-by-step usage, and troubleshooting (Bahasa Indonesia + English): [PROMPTS.md](PROMPTS.md)**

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
- **Plain chat** — attach `dist/SKILL.md` and say: *"Adopt the Logo Identity Framework in this file as your operating instructions, then start Guided Mode."*

### Which file does what

| File | What it is |
| :--- | :--- |
| `dist/logo-identity-framework.zip` | Canonical skill package: `SKILL.md` + `references/` + `templates/`, with the skill folder at the archive root (required by Claude and Gemini) |
| `dist/SKILL.md` | The entire skill flattened into one file, with all reference material appended as an appendix |
| `dist/instructions-compact.md` | ~6 KB behavior layer for size-limited instruction boxes (ChatGPT, Gemini, system prompts) |
| `dist/INSTALL.md` | Per-platform setup and troubleshooting |

Output is platform-adaptive: Logo Forms are delivered as inline **SVG** by default (no image generator needed), and the 16:9 deck as a single self-contained HTML file that prints to PDF.

## Expected Inputs

The guided session collects these; you can also give them all in the first message:

1. **Brand Basics** (required) - name, industry, what the business does, slogan, website
2. **Creative Brief** (required) - audience, personality, what the logo must express, what to avoid, touchpoints
3. **Visual Direction** (optional) - reference logos or studios, colors, typography feel
4. **Ecosystem** (optional) - sub-brands or product lines

## Standardized Outputs

1. **Brand Positioning** - Clarifies what the business is, its market position, target buying committee, and visual guardrails.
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

> "Using the `logo-identity-framework` skill, analyze the attached Detailed Brief, Moodboard, and official website URL. Output the full semiotic and 20 Brand Nouns keyword tables, generate 3 monochrome Logo Form explorations with a critical evaluation, and build the complete 16:9 dark Swiss-modernist presentation deck in Inter."
