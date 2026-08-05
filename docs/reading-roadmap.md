# Reading roadmap

This repository covers randomness, entropy and random number generators
from multiple angles. Depending on who you are and what you need, the
optimal reading path changes.

This page proposes four guided tours. Pick the one that matches your
profile, then explore freely from there.

## For software developers

You write code that needs random bytes. You want to know what to call,
what to avoid, and why.

1. [README.md](../README.md) — the big picture: taxonomy, pipeline,
   standards
2. [How not to generate randomness](how-not-to-generate-randomness.md) —
   the classic mistakes and the correct primitives
3. [Real world implementations](real-world-implementations.md) — what
   Linux, Windows, macOS, OpenSSL and libsodium actually ship
4. [Myths and misconceptions](myths-and-misconceptions.md) — the ideas
   that sound right but aren't

**Time estimate**: 30–45 minutes.

**You'll be able to**: choose the right API for your platform, avoid
predictable seeds, understand why `rand()` is not a cryptographic
primitive.

## For system administrators

You deploy services that depend on randomness. You care about boot
entropy, virtual machines, hardware sources, and failure modes.

1. [README.md](../README.md) — the production pipeline from physical
   noise to application keys
2. [Randomness in virtualized environments](virtualized-environments.md)
   — boot entropy, clone traps, snapshot rewinds, virtio-rng
3. [Hardware sources and their limits](hardware-threats.md) — RDRAND,
   RDSEED, TPM, HSM, and why mixing sources matters
4. [Real world implementations](real-world-implementations.md) — how
   operating systems actually seed and expose CSPRNGs

**Time estimate**: 45–60 minutes.

**You'll be able to**: configure entropy injection in VMs, avoid seed
persistence in golden images, understand why RDRAND alone is not a plan.

## For cryptography students

You want the theory behind the practice: entropy measures, extractors,
formal security, composition.

1. [README.md](../README.md) — the high-level map before diving into
   details
2. [Threat modeling for randomness](threat-modeling.md) — entropy as a
   relation between source and adversary
3. (Future page) **Entropy extractors and the leftover hash lemma** —
   min-entropy, smooth min-entropy, universal hashing, why SHA-256 is
   not a seeded extractor
4. (Future page) **Sponge constructions as DRBG and XOF** — Keccak,
   SHAKE, absorb/squeeze, why the same architecture plays many roles
5. (Future page) **Universal Composability for DRBGs** — why
   isolation security does not automatically compose
6. (Future page) **FIPS 140-3 health tests** — startup vs continuous,
   repetition count, adaptive proportion

**Time estimate**: 3–5 hours across multiple sessions.

**You'll be able to**: reason about entropy in formal terms, understand
why conditioning never creates entropy, evaluate DRBG constructions
beyond statistical tests.

## For teachers and trainers

You want to explain RNG concepts to others. You need pedagogical
examples, common misconceptions, and real incidents.

1. [Why this repository exists](why-this-repo-exists.md) — the origin
   story and the method behind the content
2. [README.md](../README.md) — the core taxonomy and pipeline
3. [Myths and misconceptions](myths-and-misconceptions.md) — the table
   of ideas that survive because they sound right
4. [How not to generate randomness](how-not-to-generate-randomness.md)
   — concrete examples of what fails and what works
5. Classic incidents to discuss: Debian OpenSSL 2008, PlayStation 3
   ECDSA nonce, Android Bitcoin wallets 2013, VM cloning failures

**Time estimate**: 1–2 hours of preparation, then reusable.

**You'll be able to**: structure a lesson on randomness, debunk common
myths, illustrate with real incidents that students remember.

## For the curious

No profile fits? Start with the README, then jump to whichever page
catches your eye. This repository is modular: each page stands alone,
and cross-links point to related topics.

If a future page interests you, check the issues on GitHub. That's
where the roadmap extends.

## How this roadmap was built

The profiles emerged from a collaborative review process documented in
[Why this repository exists](why-this-repo-exists.md). Each path
reflects a real question someone asked: "What should I call?", "How do
I configure my VM?", "Why is entropy not what I thought?", "How do I
teach this?"

If your profile is missing, open an issue. The roadmap grows with its
readers.
