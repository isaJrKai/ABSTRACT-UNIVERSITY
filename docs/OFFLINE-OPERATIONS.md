# Offline operations and learner data

## What works offline

The learning app is a static HTML document. Once the repository is downloaded, the core lessons and app logic work locally without a server. Do not add external fonts, remote scripts, CDNs or image dependencies to the core app if offline operation is required.

## Where progress lives

Lesson completion, personal notes and spaced-repetition scheduling are stored in the browser's local storage on the current browser profile. This is local to that browser and device; it is not automatically synchronised to GitHub or another computer.

## Protect your progress

- Do not clear browser site data before exporting or backing up your progress.
- Keep personal notes private; do not commit them to a public repository.
- Before moving computers, use the app's backup/export feature if available. If no export control is present in the current build, use the browser developer tools only if you understand the local-storage data format, or add a dedicated export/import feature before relying on the app for long-term records.
- Keep a separate copy of important handwritten exam work and lab evidence.

## Rebuilding

The canonical source is in `courses/`, `source/` and `tools/`. Run `python3 tools/build.py` in an environment with the dependencies listed at the top of that script. Inspect the generated app, PDFs and flashcards before committing them. Never overwrite learner progress as part of a content rebuild.

## Windows application packaging

The current release is an offline browser app, not a native Windows executable. A trustworthy native release requires a packaging toolchain, pinned dependencies, reproducible build, application icon and metadata, Windows testing, code signing if available, and a release checksum. Do not distribute an untested installer or claim it is offline until tested on a disconnected machine.

## Security

Never store GitHub tokens, API keys, passwords or other credentials in the repository, PDFs, screenshots, logs or lesson notes. Revoke any credential accidentally exposed in a chat or commit. Use GitHub's authenticated integration or a local credential manager for repository access.
