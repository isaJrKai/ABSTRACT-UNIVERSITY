# Abstract University

A personal, offline-first university for rigorous self-study. The repository is the canonical source for the curriculum, app, study materials and reproducible build.

## Start here

1. Download this repository with **Code → Download ZIP** and extract it.
2. Open `index.html` in a modern browser. No server or internet connection is required for the core learning experience.
3. Start with **00 — Mudaala and Warrantline**, then follow the curriculum map in [docs/CURRICULUM.md](docs/CURRICULUM.md).
4. Read a lesson, close it, explain the idea aloud, solve the problems before revealing answers, and review the flashcards.
5. Use [docs/ASSESSMENT.md](docs/ASSESSMENT.md) for weekly exams and practical work.

The app stores notes, lesson completion and review scheduling in that browser's local storage. Use the export/backup guidance in [docs/OFFLINE-OPERATIONS.md](docs/OFFLINE-OPERATIONS.md) before clearing browser data or changing computers.

## What is included

- `index.html`: self-contained offline learning app, with lessons, examples, answer reveals, notes, exams and spaced-repetition cards.
- `courses/`: course source in readable Markdown.
- `source/c1.py` and `source/c2.py`: structured source for the thinking-tools curriculum.
- `cards/flashcards.csv`: Anki-compatible flashcards.
- `pdf/`: printable course and study volumes.
- `slides/`: lesson slide decks.
- `tools/build.py`: rebuilds the app, flashcards and printable course outputs from source. See the build requirements at the top of the script.

## Curriculum

The programme covers logic and reasoning; epistemology and evidence; cognitive bias and heuristics; metacognition and learning; artificial intelligence and model weights; systems and engineering; mathematics, physics and visual form; the bookshelf; and applied labs in Mudaala and Warrantline. The bookshelf includes focused study guides for *Thinking in Systems*, *Designing Data-Intensive Applications*, *Reinforcement Learning: An Introduction*, *The Mom Test*, *High Output Management* and *Zero to One*. The requested central concepts—including idempotency (the likely intended word behind “idiopetemcy”) and the Bene Gesserit’s political influence in *Dune*—are in the thinking-tools source.

Read [the curriculum map](docs/CURRICULUM.md), [assessment standards](docs/ASSESSMENT.md), and [offline operations](docs/OFFLINE-OPERATIONS.md).

## Accuracy and versioning

Treat claims about live products as versioned engineering facts, not timeless descriptions. Mudaala's target operating model is coordinated commerce: in-app orders, seller decisions, payment integration, independent fulfilment partners, delivery tracking, reconciliation, customer care, returns and refunds. A capability is not “implemented” merely because it appears in a schema or plan; verify the live route, interface, integration, state transitions and tests.

Warrantline lessons distinguish a worker's claim from independently reproduced evidence. Never use the university to publish credentials, secrets, API keys or personal access tokens.

## Windows desktop installer

A Windows x64 NSIS installer is built from the same offline app by GitHub Actions. Open the [Windows packaging workflow](https://github.com/isaJrKai/ABSTRACT-UNIVERSITY/actions/workflows/windows-app.yml), select the latest successful run, and download the `Abstract-University-Windows-Installer` artifact. The installer is currently unsigned, so Windows may show a SmartScreen warning. The core lessons work without internet after installation; optional external reading links need a connection. The Actions artifact is retained for 30 days, while the source and rebuild workflow remain in this repository.
