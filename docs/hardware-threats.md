# Hardware sources and their limits

Hardware looks like the ultimate answer: real physics, real noise. It is
also a place where trust, failure modes and marketing mix together.

## The usual suspects

| Source | What it gives | Main limits |
| --- | --- | --- |
| Intel RDRAND | DRBG output from an on die source | Opaque design, trust in the vendor |
| Intel RDSEED | Entropy source output | Still conditioned on chip |
| TPM | Measured boot, sealed keys, some entropy | Slow, firmware dependent |
| Secure Enclave | Key storage and generation | Closed design, platform bound |
| HSM | Certified generation and storage | Cost, integration, certification scope |

## Why RDRAND alone is not a plan

An on die generator is fast and convenient, but its internal health tests
and conditioning are invisible from software. A bug, a bias or a backdoor
would be undetectable from the operating system. That is why serious
designs treat it as one input among many, never as the only source.

## The safe pattern

- Mix independent sources: hardware, interrupt timings, user events.
- Condition with audited cryptographic primitives.
- Keep continuous health tests running.
- Fail closed when a source misbehaves.

This is exactly the pipeline described in [README.md](../README.md):
source, conditioning, expansion.

See also [Virtualized environments](virtualized-environments.md).
