---
name: logo-identity-framework
description: Run a complete brand positioning synthesis, semiotic keyword expansion, monochrome Logo Form exploration, critical logo evaluation, and 16:9 dark Swiss-modernist presentation deck in Inter. Use when the user provides a brand brief, brand audit, moodboard, or website URL and asks for logo concepts, Brand Noun keyword expansion, Icon/Index/Symbol mapping, Identity Concept Wheel analysis, Sagi Haviv logo evaluation, monochrome logo explorations, or a client-ready logo identity deck.
---

# Logo Identity Framework

Transform raw brand discovery materials into a rigorous, client-ready logo identity system: structured semiotic keyword tables, monochrome Logo Form explorations, critical design audits, and a 16:9 dark Swiss-modernist presentation deck set strictly in Inter.

## When to Use

- The user uploads or references a Creative Brief, Brand Audit, Moodboard, or official website and asks for logo concepts or a brand identity direction.
- The user wants to expand brand keywords beyond obvious industry cliches using Semiotics (Signified/Signifier, Icon/Index/Symbol), Allan Peters' Brand Noun Process, the Identity Concept Wheel, and Sagi Haviv's three criteria.
- The user asks to critique, refine, or test logo forms in pure monochrome before applying brand colors.
- The user requests a 16:9 presentation deck or PDF showcasing Idea Articulation, Verbal Identity Concept, keyword matrices, and Logo Form explorations in a strict dark Swiss-modernist layout with zero AI visual clutter.

## Required Inputs

Collect or extract as many of the following inputs as the user provides before starting conceptual work:

1. **Brand Audit** - Existing logo weaknesses, color/font inconsistencies, favicon gaps, and sub-brand fragmentation.
2. **Detailed Creative Brief** - Business model, target audience/buying committee, brand personality, style attribute scales, what to include, what to avoid, and key touchpoints (web, merchandise, research watermarks, sub-brands).
3. **Moodboard and Visual Direction** - Approved studio logo references, color palette tokens, graphic/grid rules, and typography direction.
4. **Official Website (URL or copy)** - Live value proposition, proprietary frameworks, founder narrative, and primary call to action.
5. **Ecosystem Context (Optional)** - Sub-brands (podcasts, product lines, initiatives) that must visually connect to the parent brand while retaining independent personality.

If one or two inputs are missing, state your assumptions briefly and proceed using the available sources. Never invent verifiable company facts (revenue tiers, slogans, client counts, or proprietary framework names).

## Guided Mode (Default When Inputs Are Not Yet Provided)

If the user starts the framework without attaching brand material (for example, "make me an IdentityFramework" plus this repository's URL), run a guided session instead of waiting silently. Converse in the user's language; keep the analytical tables and deck copy in English.

1. **Welcome** - In 3 sentences or fewer, say what the framework will produce and that the user can type answers, paste text, upload files (PDF, images), or share a URL at every question. Any question can be answered "skip".
2. **Intake, one question per message** - Ask in this order and wait for each answer:
   1. Brand name, one-line description of what the business does, and official website URL.
   2. Creative Brief: audience or buying committee, personality, style attributes, what to include, what to avoid, key touchpoints.
   3. Brand Audit: the current logo and what is wrong with it (upload the logo if one exists).
   4. Moodboard: reference logos, studios, colors, or typography the client likes.
   5. Ecosystem: sub-brands, podcasts, or product lines that must connect to the parent brand.
   If an answer is thin, ask at most one follow-up, then move on.
3. **Confirm** - Summarize the collected inputs in 5 to 8 bullets, list any assumptions, and ask the user to confirm or correct before Step 1.
4. **Checkpoints** - After each workflow step below, deliver the output and ask: continue to the next step, or revise this one. Do not run all steps in one message unless the user asks for it.
5. **Finish** - After Step 4, ask whether the user wants the Step 5 deck (as a single self-contained HTML file) and whether any option should be refined further.

If the user already supplied the inputs in their first message, skip to Confirm.

## Workflow

Execute the five steps below in sequence. Load the supporting files in `references/` and `templates/` as needed so every output matches the exact schema and visual standard.

### Step 1: Audit Brand Positioning Before Sketching

Before proposing any visual form, synthesize the business reality in three short sections so the logo never lands in the wrong industry category (for example, styling a B2B consultancy like an industrial contractor):

- **What the organization actually is** - Core business model, primary services, proprietary frameworks, and media/sub-brand ecosystem.
- **Market positioning** - Core value proposition, exact target audience and buying committee, revenue/market segment, and commercial posture (such as selective intake vs. high-volume).
- **Brand character and visual guardrails** - Desired personality traits, explicit problems from the audit, and hard visual boundaries from the brief.

### Step 2: Expand Keywords with the 4-Framework Methodology

Read `references/frameworks-guide.md` for full methodology rules and `templates/keyword-expansion-tables.md` for exact output schemas. Deliver all four analytical tables in English:

1. **Semiotics Lock Table** - Define `Signified` (core meaning to communicate), `Who Signify` (audience interpreting the mark), and `Signifier` (visual form output).
2. **20 Concrete Brand Nouns Table (Allan Peters + Icon/Index/Symbol)** - Generate 15 to 20 drawable concrete nouns (zero abstract adjectives) organized into 4 strategic brand clusters. Classify each noun as `Icon`, `Index`, or `Symbol`, state its `Signified`, and tie it directly to the brief. Follow the table with 3 high-leverage **2-Noun Pairings** combining nouns from different clusters into single silhouettes.
3. **Identity Concept Wheel Matrix (3 x 4)** - Map `Logos`, `Monogram`, and `Wordmark` across `01. Corp Activity`, `02. Corp Ideals`, `03. Corp Name`, and `04. Abstract`. Omit plain `Signatures` if the brief rejects text-only marks. Highlight the priority sweet spots, hidden typographic opportunities, and zones to avoid.
4. **Sagi Haviv 3-Filter Evaluation Table** - Stress-test candidate keyword clusters against `Appropriate`, `Distinctive`, and `Simple`. Assign clear `Priority 1`, `Priority 2`, or `Reject` decisions, explicitly discarding literal industry cliches.

### Step 3: Generate 3 Monochrome Logo Form Explorations

Test pure silhouette strength in black and white before introducing color. Read `references/logo-prompt-patterns.md` before generating visual explorations.

- Build **3 genuinely contrasting directions** derived from your Priority 1 clusters (for example: one architectural monogram, one abstract/conceptual symbol from a 2-noun pairing, and one hybrid structural-curved mark).
- Render every exploration as a **16:9 flat 2D monochrome slide** on pure `#000000` (white mark) or warm neutral off-white (black mark): large centered mark above, smaller horizontal lockup (`Mark + Brand Name` in clean neo-grotesk Inter SemiBold) below.
- Keep marks strictly 2D flat vector with wide, scalable negative-space channels. Never add gradients, 3D renders, drop shadows, mockups, or decorative borders.
- Accompany each visual with a concise 2-to-3 sentence **Deck Copy** rationale written in direct, concrete English.

### Step 4: Run Critical Self-Evaluation and Revise

Evaluate every generated Logo Form ruthlessly against the brief before treating it as client-ready. Score all 3 options in a comparison table covering:

- **Positioning Fit** - Does it look like the client's actual category, or does it misread as a neighboring industry?
- **Brand Personality Fit** - Does it match the founder/brand tone without slipping into corporate stiffness or cartoonish playfulness?
- **Ecosystem and Sub-Brand Scalability** - Can it sit cleanly as a small endorsement stamp, 16px favicon, monochrome data watermark, and embroidered mark?
- **Fatal Flaw Audit** - Check specifically for: (a) excessive similarity to a moodboard reference, (b) accidental reading as the wrong initial letter, (c) overused stock/fintech/industry cliches, and (d) thin negative-space gaps that bleed at small sizes.

If any option fails the Fatal Flaw Audit, replace or refine it with a revised visual and explain the exact fixes made.

### Step 5: Assemble the 16:9 Dark Swiss-Modernist Presentation Deck

When the user requests a PDF or 16:9 slide deck, read `references/presentation-spec.md` and `templates/slide-deck-blueprint.md` and enforce every design token strictly:

- **Canvas and Surface Palette** - Pure `#000000` slide canvas, `#FFFFFF` primary headlines, `#8E8E93` muted section labels and body copy, `#48484A` flat card surfaces with `#636366` header strips (for Verbal: Identity Concept).
- **Typography** - Single typeface family: **Inter** (Regular 400, Medium 500, SemiBold 600). No secondary display fonts, no decorative serifs.
- **Exact Slide Sequence** - Follow the 11-to-14 slide editorial flow: Main Idea -> Visual Synthesis -> Brand Audit & Positioning -> Logo References -> Typography -> Logo Form Divider -> Idea Articulation -> Verbal: Identity Concept (Icon / Index / Symbol) -> 20 Brand Nouns -> Identity Concept Wheel -> Sagi Haviv Filter -> Monochrome Logo Form Explorations (one option per slide).
- **Anti-Slop Enforcement** - Zero purple/neon gradients, zero glowing borders, zero glassmorphism, zero floating orbs, zero emoji bullets, zero rounded-square icon bento grids, and zero AI filler buzzwords.

## Deliverable Checklist

Verify every item before finalizing your output:

- [ ] Brand positioning distinguishes the client's true category from neighboring industries.
- [ ] All 15 to 20 Brand Nouns are concrete drawable objects (zero abstract adjectives).
- [ ] All 4 analytical tables (Semiotics, Brand Nouns, Identity Concept Wheel, Sagi Haviv Filter) are complete and grounded in the client's actual brief.
- [ ] All 3 Logo Form explorations are monochrome 2D flat vector with clean horizontal lockups and verified for 16px legibility and originality.
- [ ] Any generated 16:9 presentation deck uses pure `#000000` backgrounds, Inter typography only, and zero decorative AI clutter.
- [ ] Copy contains zero banned AI buzzwords (no "elevate", "empower", "seamless", "holistic", "cutting-edge", "unlock", "testament", "beacon", "landscape", "synergy", "tapestry", "delve").

## Gotchas

- **Moodboard Derivation Trap** - Never rotate or lightly tweak a logo from the client's moodboard. Use moodboard references for proportion, weight, and geometric grammar, never for silhouette copying.
- **Wrong-Letter Reading** - Abstract corner frames or diagonal bars frequently read as unintended initials (such as `L`, `V`, or `W`). Always inspect the standalone silhouette without the wordmark.
- **Industry Misattribution** - When a B2B agency serves a heavy industry (construction, logistics, energy, finance), avoid literal industry props (hard hats, cranes, rockets, stock arrows) that make the consultancy look like an operator.
- **Negative-Space Bleed** - Intricate multi-bar monograms collapse at 16px favicon size or embroidery. Favor 2 to 3 bold geometric masses separated by generous negative space.
