# 16:9 Dark Swiss-Modernist Presentation Specification

Follow this visual specification strictly when generating a presentation deck or PDF deliverable. The goal is zero visual noise and total editorial restraint.

## 1. Color Tokens

| Role | Hex Value | Usage |
| :--- | :--- | :--- |
| **Slide Canvas** | `#000000` | Primary full-bleed background across all dark-mode slides |
| **Primary Ink** | `#FFFFFF` | Display headlines, section dividers, active column titles, logo marks |
| **Muted Structural Ink** | `#8E8E93` | Left-column section labels (`Main Idea`, `Idea Articulation`), body narratives, metadata |
| **Card Surface** | `#48484A` | Rounded rectangular panels (`border-radius: 12px`) on Verbal: Identity Concept and structured cards |
| **Card Header Strip** | `#636366` | Subtle top header band inside structured cards (Index and Symbol panels) |
| **Hairline Divider** | `#2C2C2E` | Subtle 1px structural table rules and vertical column dividers |
| **Light Proof Canvas** | `#EDEAE2` or `#F5F4F0` | Optional warm neutral background for high-contrast black monochrome Logo Form slides |

## 2. Typography System

- **Typeface:** `Inter` only (fallback: `Helvetica Neue, Arial, sans-serif`). Never pair with a secondary display font or decorative serif.
- **Weight Discipline:**
  - `Inter Regular (400)` - Body paragraphs, table cells, muted section labels.
  - `Inter Medium (500)` - Subheadings, table column headers, card titles.
  - `Inter SemiBold (600)` - Primary slide headlines and horizontal logo wordmarks.
- **Alignment and Spacing:**
  - Strict left-aligned editorial hierarchy on all text slides.
  - Generous line height (`1.45` to `1.55`) for body copy; tight display leading (`1.08` to `1.15`) for 2-line headlines.
  - No all-caps body blocks; use Title Case for major headlines and Sentence Case for supporting labels.

## 3. Core Layout Archetypes

### Archetype A: Editorial Split (`Main Idea`, `Idea Articulation`)

- **Left Column (38% width):** Top-left muted section label (`#8E8E93`, 32-36px Regular). Remainder of left column stays completely empty.
- **Right Column (62% width):**
  - Top: Bold 2-line white headline (`#FFFFFF`, 44-52px Medium/SemiBold).
  - Middle: Generous vertical negative space (at least 25% of slide height).
  - Bottom: Concise 4-to-6 line muted body paragraph (`#8E8E93`, 18-20px Regular).

### Archetype B: Minimal Section Divider (`Logo Form`)

- Full `#000000` canvas.
- Single white title (`#FFFFFF`, 40-48px Regular/Medium) anchored in the top-left safe margin.
- Zero subtitles, zero icons, zero decorative shapes.

### Archetype C: Verbal Identity Concept (`Icon` / `Index` / `Symbol`)

- Top-left muted page heading (`Verbal: Identity Concept`, `#8E8E93`, 36-40px Regular).
- Three equal-width columns below with small title + 2-line muted definition above each rounded `#48484A` card:
  - **Column 1 (Icon):** Clean vertically centered list of literal baseline forms.
  - **Column 2 (Index):** Top `#636366` split header (`Literal forms` | `Visuals that indirectly suggest the product or service provided`) with a subtle vertical center rule dividing concrete visual cues on the left from strategic brand meanings on the right.
  - **Column 3 (Symbol):** Top `#636366` header (`What action will you take to build public awareness and recognition of this logo design? [BRAND ACTIVATION]`) above 3 to 4 concrete activation bullet points.

### Archetype D: Data Matrix Slides (`20 Brand Nouns`, `Identity Concept Wheel`, `Sagi Haviv Filter`)

- Top-left muted slide label + concise white slide title.
- Clean full-width dark table with `#2C2C2E` 1px horizontal rules, crisp tabular alignment, and zero heavy boxed card wrappers per cell.

### Archetype E: Monochrome Logo Form Exploration (1 Option per Slide)

- Full-bleed `#000000` (white vector mark) or warm off-white `#EDEAE2` (black vector mark).
- Centered large standalone mark in the upper-middle focal area.
- Smaller horizontal lockup (`Mark + Brand Name` in `Inter SemiBold`) centered below with generous breathing room.
- Concise 2-to-3 line rationale caption aligned cleanly at the bottom edge.

## 4. Strict Anti-Slop Guardrails

Never include any of the following elements in slides or copy:

- Purple, indigo, cyan, or neon gradients on dark backgrounds.
- Glowing borders, glassmorphism (`backdrop-blur`), radial background blobs, or floating orbs.
- Emoji bullet points or decorative icons inside rounded squares.
- Cookie-cutter SaaS bento cards wrapping single sentences.
- AI filler vocabulary (`delve`, `tapestry`, `testament`, `beacon`, `elevate`, `empower`, `unlock`, `seamless`, `cutting-edge`, `game-changer`, `revolutionize`, `holistic`, `synergy`, `landscape`, `foster`, `realm`, `embark`, `pivotal`, `nuanced`).
