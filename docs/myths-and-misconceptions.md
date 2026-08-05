# Myths and misconceptions

A compact table of the ideas that survive because they sound right.

## The table

| Myth | Reality |
| --- | --- |
| More bits means more entropy | Only if bits are independent and uniform |
| A PRNG produces fake randomness | It produces deterministic, useful pseudo-randomness |
| A CSPRNG is a high quality TRNG | A CSPRNG is a deterministic expander fed by entropy |
| SHA-256 creates entropy | Conditioning concentrates entropy, it never creates it |
| Statistical tests prove security | They detect bias, not unpredictability |
| Mersenne Twister is safe because it passes TestU01 | It is fully predictable after 624 outputs |
| A 1 bit key costs one guess | It costs 1.5 guesses on average |
| Dice are as good as chip sensors | Only outside an adversary model |
| RDRAND alone is enough | Treat every hardware source as one input among many |
| A long key is a secure key | Security is the minimum of entropy, algorithm, implementation and protocol |

## How to use this table

In a course, print it. In a code review, quote it. In a design document,
link it. Every row corresponds to a section of the main guide, and every
row has cost someone, somewhere, a real incident.

Back to the guide: [README.md](../README.md) and
[README.fr.md](../README.fr.md).
