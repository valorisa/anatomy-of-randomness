# Threat modeling for randomness

The same source can be excellent against one attacker and useless against
another. Entropy is not an absolute quantity: it is a relation between a
source and an adversary.

## Five scenarios, five conclusions

- A die thrown at home, no adversary: perfectly fine for passphrases.
- A die observed by a high speed camera: largely predictable, as Persi
  Diaconis showed for coins and dice.
- A sensor on an attacked board: biased, influenced or read by the enemy.
- A cloned virtual machine: identical state, identical outputs.
- A certified HSM in a data center: strong guarantees, audited boundaries.

## Questions to ask before trusting a source

1. Who can observe the phenomenon?
2. Who can influence it?
3. How much min-entropy remains after the attacker's knowledge?
4. Which health tests detect silent failure?
5. What happens after clone, restore or fork?

## What changes in practice

- Against a remote attacker, OS CSPRNGs are overwhelmingly sufficient.
- Against a local or physical attacker, add hardware sources and sealing.
- Against replay and cloning, add reseeding and deterministic nonces.
- Against everything, never rely on a single source.

Threat modeling turns the vague question "is it random" into the precise
question "random against whom".

Related: [Hardware threats](hardware-threats.md) and
[How not to generate randomness](how-not-to-generate-randomness.md).
