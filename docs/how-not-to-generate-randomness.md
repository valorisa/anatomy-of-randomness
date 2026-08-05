# How not to generate randomness

This page is the shortest useful page in this repository. It lists the
classic mistakes, then the correct primitives.

## Never use these for secrets

- `rand()` from the C standard library.
- `random()` and `srand()` seeded with `time(NULL)`.
- `Math.random()` in JavaScript.
- `java.util.Random` instead of `SecureRandom`.
- Python `random` module instead of `secrets`.
- Mersenne Twister (`mt19937`) for keys or tokens.
- Hand rolled linear congruential generators.
- UUIDs used as unguessable tokens.
- Nonces derived from counters that survive VM snapshots.

## Why they fail

They are deterministic, predictable, or seeded with too little entropy.
Observing a few outputs can expose the internal state. Seeding with the
current time gives an attacker a tiny search space. Cloned virtual machines
replay the exact same sequence.

## Use these instead

- `getrandom()` on Linux.
- `getentropy()` on OpenBSD and macOS.
- `arc4random()` on BSD systems.
- `BCryptGenRandom()` on Windows.
- `RAND_bytes()` from OpenSSL.
- `randombytes_buf()` from libsodium.
- `crypto.getRandomValues()` in browsers.
- Python `secrets` module for tokens.
- Java `SecureRandom` for keys and nonces.

## The one rule

If you are about to write your own generator, stop. The operating system
already ships an audited, reseeded, fork aware cryptographically secure
generator. Use it.

See also [Myths and misconceptions](myths-and-misconceptions.md) and the
main guide at [README.md](../README.md).
