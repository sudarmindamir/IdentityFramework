# Logo Identity Framework (Agent Skill)

A reusable Agent Skill that turns raw brand discovery documents (Brand Audit, Moodboard, Detailed Brief, and Official Website) into structured semiotic keyword tables, monochrome Logo Form explorations, critical logo evaluations, and a 16:9 dark Swiss-modernist presentation deck set in Inter.

## Repository Structure

```text
logo-identity-framework/
├── README.md
├── LICENSE
├── .gitignore
└── skills/
    └── logo-identity-framework/
        ├── SKILL.md
        ├── references/
        │   ├── frameworks-guide.md
        │   ├── presentation-spec.md
        │   └── logo-prompt-patterns.md
        └── templates/
            ├── keyword-expansion-tables.md
            └── slide-deck-blueprint.md
```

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

## Step 1: Upload This Skill to GitHub

Unzip this package, initialize Git inside the `logo-identity-framework/` folder, and push to a new GitHub repository:

```bash
cd logo-identity-framework
git init
git add .
git commit -m "Add logo-identity-framework agent skill"
git branch -M main
git remote add origin https://github.com/<your-username>/logo-identity-framework.git
git push -u origin main
```

## Step 2: Install via AI Agent

### Universal Agent Skills CLI (Recommended)

Works across Claude Code, Cursor, Gemini CLI, Codex, Windsurf, and compatible agents:

```bash
npx skills add <your-username>/logo-identity-framework
```

To install globally across all projects:

```bash
npx skills add <your-username>/logo-identity-framework -g
```

### Manual Installation by Agent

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

## Example Usage Prompt

> "Using the `logo-identity-framework` skill, analyze the attached Brand Audit, Moodboard, Detailed Brief, and official website URL. Output the full semiotic and 20 Brand Nouns keyword tables, generate 3 monochrome Logo Form explorations with a critical evaluation, and build the complete 16:9 dark Swiss-modernist presentation deck in Inter."
