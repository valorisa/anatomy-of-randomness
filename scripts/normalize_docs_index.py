#!/usr/bin/env python3
"""Normalize the docs index section of both README files.

This utility is idempotent and self-healing: it truncates everything after
the first occurrence of the docs index heading (removing duplicates or
corrupted leftovers from bad terminal pastes), then appends exactly one
clean section.

Usage:
    python3 scripts/normalize_docs_index.py

Safe to run at any time, including when the READMEs are already clean.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EN_BODY = """## The docs folder

- [Why this repository exists](docs/why-this-repo-exists.md)
- [How not to generate randomness](docs/how-not-to-generate-randomness.md)
- [Real world implementations](docs/real-world-implementations.md)
- [Randomness in virtualized environments](docs/virtualized-environments.md)
- [Hardware sources and their limits](docs/hardware-threats.md)
- [Threat modeling for randomness](docs/threat-modeling.md)
- [Myths and misconceptions](docs/myths-and-misconceptions.md)
- [Sponge constructions as DRBG and XOF](docs/sponge-drbg.md)
"""

FR_BODY = """## Le dossier docs

- [Pourquoi ce dépôt existe](docs/why-this-repo-exists.md)
- [Comment ne pas générer d'aléa](docs/how-not-to-generate-randomness.md)
- [Implémentations réelles](docs/real-world-implementations.md)
- [Aléa en environnements virtualisés](docs/virtualized-environments.md)
- [Sources matérielles et leurs limites](docs/hardware-threats.md)
- [Modélisation de menace](docs/threat-modeling.md)
- [Mythes et idées reçues](docs/myths-and-misconceptions.md)
- [Constructions sponge comme DRBG et XOF](docs/sponge-drbg.md)
"""

TARGETS = [
    (ROOT / "README.md", "## The docs folder", EN_BODY),
    (ROOT / "README.fr.md", "## Le dossier docs", FR_BODY),
]


def normalize(path: Path, heading: str, body: str) -> None:
    """Truncate after the first index heading, then append one clean section."""
    text = path.read_text(encoding="utf-8")
    idx = text.find("\n" + heading)
    base = text[:idx] if idx != -1 else text
    final = base.rstrip("\n") + "\n\n" + body
    path.write_text(final, encoding="utf-8")
    print(f"{path.name}: docs index normalized.")


def main() -> None:
    for path, heading, body in TARGETS:
        normalize(path, heading, body)


if __name__ == "__main__":
    main()
