# Randomness in virtualized environments

Virtual machines are where entropy problems hide the longest. The guest
believes it booted normally, while the hypervisor gave it almost nothing.

## The boot entropy problem

A fresh VM has no disk timings, no human input and little interrupt
diversity. Early boot services may generate keys before the guest CSPRNG
is properly seeded. This produced real incidents on embedded images and
cloud templates.

## How modern hypervisors help

- `virtio-rng` forwards entropy from the host to the guest.
- Virtual TPMs provide measured boot and sealed storage, not raw entropy.
- Hyper-V and VMware expose host entropy through paravirtual devices.
- Cloud providers seed instances from their own entropy infrastructure.

## The clone and snapshot traps

Cloning a VM copies the RNG state. Restoring a snapshot rewinds it. Two
guests can then emit identical keys, nonces and session identifiers.

Mitigations:

- Reseed after clone, restore and migration when the platform allows it.
- Prefer OS APIs that detect fork and snapshot style duplication.
- Never persist seeds in images or templates.
- Use deterministic nonce constructions where replay is unacceptable.

## Checklist for administrators

1. Enable `virtio-rng` or the platform entropy device.
2. Verify the guest CSPRNG is seeded before services start.
3. Remove seed files from golden images.
4. Test clone and restore behavior on your platform.

Related pages: [Hardware threats](hardware-threats.md) and
[Threat modeling](threat-modeling.md).
