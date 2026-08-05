#!/usr/bin/env python3
"""Assemble docs/sponge-drbg.md from embedded segments and self-check it."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "docs" / "sponge-drbg.md"

SEG1 = """# Sponge constructions as DRBG and XOF

This companion page explores one of the most versatile primitives in
modern cryptography: the sponge construction. It explains how the same
architecture behind SHA-3 and SHAKE can act as a hash, an extendable
output function, a key derivation tool, a conditioner, and even a
deterministic random bit generator.

For the general taxonomy of generators used in this repository, read the
[main guide](../README.md) first. For why conditioning never creates
entropy, see [myths and misconceptions](myths-and-misconceptions.md).

## What is a sponge

A sponge processes data in two phases, absorb and squeeze, around an
internal state of fixed width.

    state: 1600 bits = rate r (exposed) + capacity c (hidden)

    absorb:   each input block XORed into the rate, then Keccak-f
    squeeze:  the rate emitted as output, then Keccak-f, per block

The 1600-bit state is split into two parts:

- Rate (r): the part that receives input and yields output.
- Capacity (c): the hidden part, never directly exposed, that carries
  the security.

For SHAKE128, r = 1344 and c = 256. For SHAKE256, r = 1088 and
c = 512. SHA3-256 also uses r = 1088 and c = 512, but differs in domain
separation: SHA-3 pads with 0x06, SHAKE with 0x1F. That small byte is
what makes SHAKE a different function, not "SHA-3 with a longer
output".

## The Keccak-f[1600] permutation

The sponge heart is a permutation on 1600 bits, iterated 24 rounds.
Each round applies five steps: theta, rho, pi, chi and iota. They
provide diffusion, rotation, mixing and asymmetry.

Two properties matter for randomness applications:

- The permutation is public and deterministic: all sponge security is
  structural, not secret. There is no key to leak.
- The permutation is invertible. This is harmless for hashing, but it
  has real consequences for DRBG design, discussed below.

## Rate, capacity and security

The capacity sets the security ceiling:

- Collision and distinguishing attacks cost about c/2 work.
- SHAKE128 therefore targets 128-bit security, SHAKE256 targets
  256-bit security.
- The output length you request does not raise security: squeezing one
  megabyte from SHAKE128 still gives at most 128-bit collision
  security.

The rate sets the throughput: a larger rate means fewer permutation
calls per byte absorbed or squeezed. At fixed state width, rate and
capacity are a trade-off: r + c = 1600.

A practical rule: choose the capacity for the security level you need,
and treat extra squeezed bytes as free but not stronger."""

SEG2 = """## Sponge as a DRBG

A sponge becomes a DRBG almost for free:

1. Instantiate: absorb the seed (entropy input, nonce, personalization).
2. Generate: squeeze the requested number of bytes.
3. Reseed: absorb fresh entropy, then continue squeezing.

Because absorb mixes new input into the whole state through the
permutation, reseeding with unknown entropy restores security even
after a state compromise: this is the recovery property. An attacker
who knew the old state cannot predict outputs after a reseed with
enough fresh entropy.

Backtracking needs more care. Keccak-f is invertible, so an attacker
who learns the full 1600-bit state can run the permutation backwards
and recover earlier states, hence earlier outputs. A naive sponge DRBG
is therefore not backtracking resistant by itself.

Constructions fix this by breaking invertibility at each step, for
example by zeroing the rate part after squeezing, or by absorbing a
one-way value between outputs. With such a step, the backward
computation loses the information it needs, and past outputs stay
protected. When you evaluate a sponge-based DRBG, always ask which
mechanism provides backtracking resistance; if the answer is "none",
state compromise exposes the whole past.

## Comparison with HMAC_DRBG and CTR_DRBG

| Property | Sponge DRBG | HMAC_DRBG | CTR_DRBG (AES-256) |
| --- | --- | --- | --- |
| Core primitive | Keccak-f permutation | HMAC (hash) | AES block cipher |
| State width | 1600 bits | hash state | key, counter and V |
| Secret key handling | none, state only | key renewed by updates | key renewed by updates |
| Backtracking resistance | needs an explicit fix | built in by key update | built in by key update |
| Throughput | medium | medium | high with AES-NI |
| Standardization | FIPS 202, SP 800-185 | SP 800-90A | SP 800-90A |
| Typical home | embedded, SHA-3 hardware | general purpose | high performance servers |

The table explains why SP 800-90A standardized HMAC and CTR DRBGs:
their MAC and block-cipher cores are not invertible by an attacker
without the key, which gives backtracking resistance almost for free.
A sponge must earn it by design.

## SHAKE as a conditioner and XOF

An extendable output function is exactly a sponge whose squeeze phase
is unbounded. That makes SHAKE a natural conditioner in an entropy
pipeline: absorb raw, biased samples, then squeeze the number of bytes
the downstream consumer needs.

Two cautions apply, as for any conditioner:

- SHAKE concentrates entropy; it never creates it. Squeezing 256 bits
  from a source that held 80 bits of min-entropy gives you 80 bits of
  security, not 256.
- Use domain separation. Different squeezes for different purposes
  should use distinct customization strings (see cSHAKE below), or at
  least distinct prefixes, so that outputs for one role never collide
  with another."""

SEG3 = """## cSHAKE and KMAC for key derivation

SP 800-185 generalizes SHAKE into cSHAKE by adding two parameters: a
function name N and a customization string S. Two different S values
produce independent functions, which is exactly domain separation done
right.

KMAC is built on cSHAKE and provides a MAC and, practically, a key
derivation function. It is not "HMAC with SHA-3": there is no ipad and
opad. The key is absorbed with an encoded length, and security relies
on the capacity hiding the keyed state.

For DRBG-adjacent workflows, KMAC shines at deriving subkeys from a
master secret with explicit customization, for example
KMAC(master, "session-key", L) for a session key and
KMAC(master, "nonce-key", L) for a nonce key. Each derived key is
independent because the customization strings differ.

## Sponge as an entropy extractor

Absorbing mixes input bits into the state, so a sponge behaves like a
strong hash used as a conditioner: it spreads and concentrates
min-entropy. It is however not a seeded extractor in the formal sense
of the leftover hash lemma, and no theorem guarantees its output is
close to uniform for arbitrary weak sources.

The engineering conclusion is unchanged from the rest of this
repository: estimate the min-entropy of your source, squeeze no more
than you put in, and treat the sponge as a heuristic cryptographic
conditioner validated by practice, not by an extraction proof.

## Real-world usage

- FIPS 202 and SP 800-185 make SHA-3, SHAKE, cSHAKE and KMAC official
  NIST primitives.
- The eXtended Keccak Code Package (XKCP) is the reference
  implementation family.
- Ethereum hashes with Keccak-256, the pre-standardization variant of
  SHA-3.
- Ascon, winner of the NIST lightweight cryptography competition, is a
  sponge-style permutation design.
- Hardware projects such as OpenTitan ship SHA-3 and KMAC cores, which
  makes sponge-based conditioning and DRBGs natural on those platforms.

## When to use a sponge DRBG

Use it when:

- you already have SHA-3 or KMAC hardware and want one primitive for
  hashing, MAC, KDF and DRBG;
- you target constrained devices where code size matters;
- you need XOF-style variable-length outputs natively.

Prefer HMAC_DRBG, CTR_DRBG or your OS CSPRNG when:

- you want a construction standardized in SP 800-90A with mature
  validations;
- you need maximum throughput on servers with AES acceleration;
- you do not want to reason yourself about backtracking fixes.

And in application code, the rule of this repository stands: call the
platform primitives listed in
[how not to generate randomness](how-not-to-generate-randomness.md) and
let the operating system do the plumbing.

## Further reading

- [Keccak team reference documents](https://keccak.team/keccak.html)
- [FIPS 202, SHA-3 standard](https://csrc.nist.gov/publications/detail/fips/202/final)
- [NIST SP 800-185](https://csrc.nist.gov/publications/detail/sp/800-185/final)
- [XKCP on GitHub](https://github.com/XKCP/XKCP)
- [NIST lightweight cryptography, Ascon](https://csrc.nist.gov/projects/lightweight-cryptography)
- [Back to the main guide](../README.md)"""


def build() -> str:
    return "\n\n".join([SEG1, SEG2, SEG3]) + "\n"


def check(content: str) -> bool:
    lines = content.splitlines()
    ok = True

    def report(name: str, passed: bool) -> None:
        nonlocal ok
        print(("PASS" if passed else "FAIL") + ": " + name)
        ok = ok and passed

    report("single h1", sum(1 for l in lines if l.startswith("# ")) == 1)
    report("no double blank lines", "\n\n\n" not in content)
    report("single final newline",
           content.endswith("\n") and not content.endswith("\n\n"))
    report("no trailing whitespace",
           all(not l.endswith((" ", "\t")) for l in lines))

    def heading_spacing(lines: list) -> bool:
        for i, l in enumerate(lines):
            if l.startswith("#"):
                before = i == 0 or lines[i - 1] == ""
                after = i == len(lines) - 1 or lines[i + 1] == ""
                if not (before and after):
                    return False
        return True

    report("headings surrounded by blank lines", heading_spacing(lines))
    return ok


def main() -> None:
    content = build()
    if not check(content):
        raise SystemExit("checks failed; file NOT written")
    TARGET.write_text(content, encoding="utf-8")
    print("wrote " + str(TARGET) + " (" + str(len(content.splitlines())) + " lines)")


if __name__ == "__main__":
    main()
