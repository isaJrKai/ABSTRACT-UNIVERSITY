# Offline operations and learner data

## What works offline

The learning app is a static HTML document. Once the repository is downloaded, the core lessons and app logic work locally without a server. Do not add external fonts, remote scripts, CDNs or image dependencies to the core app if offline operation is required.

## Where progress lives

Lesson completion, personal notes and spaced-repetition scheduling are stored in the browser's local storage on the current browser profile. This is local to that browser and device; it is not automatically synchronised to GitHub or another computer.

## Protect your progress

- Do not clear browser site data before exporting or backing up your progress.
- Keep personal notes private; do not commit them to a public repository.
- Before moving computers, select **Export my progress** in the app and keep the downloaded JSON backup somewhere safe. On the new browser, use the file picker on the home screen to import it. Import merges entries by key; still keep an untouched copy of the original backup.
- Keep a separate copy of important handwritten exam work and lab evidence.

## Rebuilding

The canonical source is in `courses/`, `source/` and `tools/`. Run `python3 tools/build.py` in an environment with the dependencies listed at the top of that script. Inspect the generated app, PDFs and flashcards before committing them. Never overwrite learner progress as part of a content rebuild.

## Windows application packaging

The repository includes an Electron shell with Node integration disabled, context isolation and sandboxing enabled. GitHub Actions builds a Windows x64 NSIS installer and uploads it as the `Abstract-University-Windows-Installer` artifact. The installer is unsigned; Windows SmartScreen may warn. The package includes the local HTML app, courses, PDFs, slides, cards and documentation. The core lessons are local; optional links to external references require internet access. Test installation and launch on a disconnected Windows machine before treating offline operation as fully verified.

## Security

Never store GitHub tokens, API keys, passwords or other credentials in the repository, PDFs, screenshots, logs or lesson notes. Revoke any credential accidentally exposed in a chat or commit. Use GitHub's authenticated integration or a local credential manager for repository access.
