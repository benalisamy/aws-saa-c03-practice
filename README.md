# AWS SAA-C03 — Solutions Architect Practice

An editorial, distraction-free practice workspace for the **AWS Certified Solutions Architect – Associate (SAA-C03)** exam, updated for 2026–2027 AWS services and architecture best practices.

---

## Content Overview

- **260 Practice Exam Questions** — 4 weighted 65-question mock sets (`SET 01`–`SET 04`) plus a **Final Simulation** mode that draws 1 random scenario variant per concept across all 65 distinct architecture concepts.
- **676 Topic Drills** — Micro-quizzes organized across 9 AWS service modules with instant per-question feedback.
- **100 Architecture Flashcards** — Comparative active-recall cards with category filtering and keyboard flipping (`Space`, `←`, `→`).
- **Study Guide** — 36 searchable scenario decision rules and 22 service comparison matrices.

---

## Key Features

### Distraction-Free Exam Mode
- **Zero Pre-Answer Spoilers**: Question domain, AWS service tags, and concept titles stay hidden until submission (or until all required options are selected in Review Mode).
- **Persistent 130-Minute Timer**: Timed sessions track wall-clock deadlines (`deadlineAt`) and elapsed duration cleanly across browser refreshes (`F5`) and tab visibility changes.
- **Navigator, Flagging & Shortcuts**: Jump directly between questions, flag items for review, and navigate via keyboard (`A`–`E` / `1`–`5` to select, `←` / `→` to move, `F` to flag, `Esc` to close modals).
- **Anti-Memorization Randomizer**: Independently toggle question-order and answer-option (`A`–`D` / `A`–`E`) shuffling while preserving accurate rationale mapping.

### Scoring, Review & Persistence
- **Timed vs. Review Modes**: Simulate real 130-minute exam conditions or study interactively with immediate architecture rationales.
- **Transparent Practice Scoring**: Linear estimated 100–1000 score paired with the 720 indicative target, per-domain progress bars, and full answer review filters (`All`, `Incorrect`, `Correct`, `Unanswered`, `Flagged`).
- **Detailed Rationales**: Every question includes an architecture summary, explanation of why the correct option works, distractor-by-distractor analysis, key takeaways, and an official `docs.aws.amazon.com` reference link.
- **LocalStorage Recovery**: Active exam sessions and past attempt history persist automatically in `localStorage`.
- **Light & Dark Themes**: Warm editorial Light Mode by default (`Newsreader` + `Inter` + `JetBrains Mono`) with a Dark Mode toggle in the sidebar.

---

## SAA-C03 Domain Weightings (Per 65-Question Set)

| Domain | Questions / Set | Share |
| :--- | :---: | :---: |
| **Domain 1**: Design Secure Architectures | 20 | 30.8% |
| **Domain 2**: Design Resilient Architectures | 17 | 26.2% |
| **Domain 3**: Design High-Performing Architectures | 15 | 23.1% |
| **Domain 4**: Design Cost-Optimized Architectures | 13 | 20.0% |

---

## Getting Started

### Prerequisites
- Node.js 18+ and npm
- Python 3.10+ *(optional, only needed to regenerate or audit the question bank)*

### Run with Docker (No Node.js Required)

```bash
docker compose up -d --build
```

Then open **http://localhost:8080** in your browser. To stop the container:

```bash
docker compose down
```

### Run Locally (Node.js)
```bash
npm install
npm run dev
```

On Windows, you can also double-click `launch_quiz.bat` at the project root.

### Production Build
```bash
npm run build
```

---

## Question Bank Pipeline (`scripts/`)

All 260 exam questions live in `src/data/examQuestions.json` and are generated deterministically from modular domain catalogs (`scripts/catalog_domain1.py`–`4.py` and `scripts/multichoice_catalog.py`).

```bash
# Regenerate src/data/examQuestions.json from source catalogs
python scripts/exam_pipeline.py generate

# Run schema validation, psychometric bias audit, and pattern-bot check
python scripts/exam_pipeline.py audit

# Inspect domain, concept, and service distribution statistics
python scripts/exam_pipeline.py stats

# Validate schema only
python scripts/exam_pipeline.py validate-schema

# Run deep lexical & distractor-reuse audit
python scripts/deep_objective_audit.py
```

---

## Tech Stack

- **Frontend**: React 18, Vite 6, Tailwind CSS 3, Lucide React, Canvas Confetti
- **Container**: Multi-stage non-root Docker image (`node:20-alpine` builder + `nginxinc/nginx-unprivileged:1.27-alpine`)
- **Tooling & Auditing**: Python 3 modular catalog generator and psychometric bias test suite
