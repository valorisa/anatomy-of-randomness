# Why this repository exists

This repository was born from a YouTube comment.

A video about randomness, entropy and random number generators sparked a
long discussion thread. One comment, well intentioned and mostly right,
mixed a few concepts that matter a lot in cryptography: it presented a
CSPRNG as a high quality TRNG, called pseudo-random generators fake, and
treated a linear congruential generator as stateless.

## From one comment to a cross-review

Two independent language model analyses of the same comment were compared,
criticized and revised iteratively, with a human referee arbitrating the
disagreements. Concessions were made on both sides. Scores were revised.
Terminology was standardized on NIST vocabulary.

The method mattered more than the models. Each objection had to be
justified, each correction had to be argued, and each apparent disagreement
had to be classified as either a real conceptual difference or a simple
vocabulary mismatch.

## From a cross-review to a repository

Correcting a single comment would have fixed one thread. Writing a durable
guide fixes every future thread. This repository is the durable version:
the taxonomy, the pipeline, the standards, the incidents and the myths,
organized so that a curious beginner and a security engineer can both find
what they need.

## What this story shows

- A mostly right statement can still hide a structuring error.
- Length is not randomness, and pseudo is not fake.
- Entropy is harvested, conditioned and expanded; it is never created.
- The best version of an analysis is the one that survived argued criticism.

Read the guide in English at [README.md](../README.md) or in French at
[README.fr.md](../README.fr.md).
