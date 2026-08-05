# Repository scripts

This folder hosts small maintenance utilities for the repository.

## normalize_docs_index.py

### When to use it

- After a terminal paste of heredoc blocks went wrong and the docs index
  section of a README got duplicated or corrupted.
- After adding or renaming a page in `docs/`, to regenerate the index in
  both README files (edit the lists in the script first).
- Any time you want to guarantee exactly one clean index section.

### Properties

- Idempotent: running it twice changes nothing.
- Self-healing: duplicates and corrupted leftovers after the first index
  heading are removed.
- Markdownlint friendly: one blank line before the heading, a single
  trailing newline, unique headings.

### How to run

    python3 scripts/normalize_docs_index.py

Then verify and commit:

    npx --yes markdownlint-cli --config .markdownlint.json "**/*.md"
    git add README.md README.fr.md
    git commit -m "chore: normalize docs index in READMEs"
    git push

### Limits

The script only manages the docs index section. Everything above the index
heading is left untouched, so keep the rest of the READMEs clean by hand.
