# Real world implementations

Theory names DRBGs and entropy sources. Practice names APIs. This page
maps the two.

## What systems actually ship

| Platform | Main generator | Notes |
| --- | --- | --- |
| Linux | ChaCha20 based CRNG | Exposed via `getrandom()` and `/dev/urandom` |
| OpenBSD | ChaCha20 | `arc4random()` family, fork aware |
| Windows | CNG, `BCryptGenRandom` | Seeded from multiple sources |
| macOS and iOS | CoreCrypto, Security Framework | `SecRandomCopyBytes` |
| OpenSSL 3.x | EVP_RAND DRBGs | HMAC, CTR and Hash DRBG chains |
| libsodium | `randombytes_buf` | Delegates to the OS by default |
| Browsers | `crypto.getRandomValues` | Backed by the OS CSPRNG |

## What this table teaches

- Nobody exposes raw sensors to applications.
- Every modern stack converges to one audited CSPRNG fed by many sources.
- The API name changes, the architecture does not: source, conditioning,
  expansion.

## How to read vendor documentation

When a vendor says hardware random number generator, ask which part is the
entropy source, which part conditions it, and which tests run continuously.
When a vendor says cryptographically secure, ask for the DRBG construction
and the reseeding policy.

Back to the pipeline in [README.md](../README.md).
