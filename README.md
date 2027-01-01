# Abstract University

A personal, offline-first university for rigorous self-study. The repository is the canonical source for the curriculum, app, study materials and reproducible build.

## Start here

1. Download this repository with **Code → Download ZIP** and extract it.
2. Open `index.html` in a modern browser. No server or internet connection is required for the core learning experience.
3. Start with **00 — Mudaala and Warrantline**, then follow the curriculum map in [docs/CURRICULUM.md](docs/CURRICULUM.md).
4. Read a lesson, close it, explain the idea aloud, solve the problems before revealing answers, and review the flashcards.
5. Use [docs/ASSESSMENT.md](docs/ASSESSMENT.md) for weekly exams and practical work.

The app stores notes, lesson completion and review scheduling in that browser's local storage. Use [docs/OFFLINE-OPERATIONS.md](docs/OFFLINE-OPERATIONS.md) before clearing browser data or changing computers.

## What is included

- `index.html`: self-contained offline learning app, with lessons, examples, answer reveals, notes, exams and spaced-repetition cards.
- `courses/`: course source in readable Markdown.
- `source/c1.py` and `source/c2.py`: structured source for the thinking-tools curriculum.
- `cards/flashcards.csv`: Anki-compatible flashcards.
- `pdf/`: printable course and study volumes.
- `slides/`: lesson slide decks.
- `tools/build.py`: rebuilds the app, flashcards and printable course outputs from source. See the build requirements at the top of the script.

## New advanced comparative-religion programme

The university now includes a **48-lecture, four-semester guided programme** on evil, spiritual beings, Christian demonology, Islamic jinn, African and East African religious worlds, historical occult texts, deception, ethical discernment and human purpose.

Start with [the full curriculum map](docs/CURRICULUM.md). The semester source files are:

1. [Foundations of Evil, the Unseen and Evidence](courses/07-foundations-of-evil-and-evidence.md)
2. [African Religions, Witchcraft Studies and East African Cases](courses/08-african-religions-and-east-african-cases.md)
3. [Global Occult Texts and Comparative Religious Worlds](courses/09-global-occult-texts-and-religious-worlds.md)
4. [Deception, Discernment, Protection and Human Purpose](courses/10-deception-discernment-and-human-purpose.md)

The [research reading room](docs/EVIL-SPIRITUAL-STUDIES-READING-LIST.md) contains academic books, primary texts, manuscript notes and a documentary/lecture research protocol. The [research ethics and discernment protocol](docs/RESEARCH-ETHICS-AND-DISCERNMENT.md) separates theology, history, ethnography, psychology and empirical evidence, and establishes non-escalatory personal and family safety boundaries.

The course studies religious and occult texts historically; it is not a ritual instruction manual. It does not presume that a relative has used occult practices or invite accusations. All claims about living people must be treated with care and supported by observable evidence.

## Curriculum

The wider programme covers logic and reasoning; epistemology and evidence; cognitive bias and heuristics; metacognition and learning; artificial intelligence and model weights; systems and engineering; mathematics, physics and visual form; the bookshelf; and applied labs in Mudaala and Warrantline. The bookshelf includes focused study guides for *Thinking in Systems*, *Designing Data-Intensive Applications*, *Reinforcement Learning: An Introduction*, *The Mom Test*, *High Output Management* and *Zero to One*.

## Accuracy and versioning

Treat claims about live products as versioned engineering facts, not timeless descriptions. Mudaala's target operating model is coordinated commerce: in-app orders, seller decisions, payment integration, independent fulfilment partners, delivery tracking, reconciliation, customer care, returns and refunds. A capability is not “implemented” merely because it appears in a schema or plan; verify the live route, interface, integration, state transitions and tests.

Warrantline lessons distinguish a worker's claim from independently reproduced evidence. Never use the university to publish credentials, secrets, API keys or personal access tokens.

## Windows desktop installer

A Windows x64 NSIS installer is built from the same offline app by GitHub Actions. Open the [Windows packaging workflow](https://github.com/isaJrKai/ABSTRACT-UNIVERSITY/actions/workflows/windows-app.yml), select the latest successful run, and download the `Abstract-University-Windows-Installer` artifact. The installer is currently unsigned, so Windows may show a SmartScreen warning. The core lessons work without internet after installation; optional external reading links need a connection. The Actions artifact is retained for 30 days, while the source and rebuild workflow remain in this repository.
