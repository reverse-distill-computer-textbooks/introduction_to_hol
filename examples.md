# Python, Rust, and native HOL4 examples

## One property, three implementations

Given two lists of Boolean approval records, the number of approved records in their concatenation equals the sum of their individual counts.

- [Python executable model](examples/archive_count.py)
- [Rust executable model](examples/archive_count.rs)
- [HOL4 proof script](examples/hol4/archivecountScript.sml)

These are original, intentionally small examples. They do not reproduce the historical book's examples or execute HOL88. The native theorem quantifies over all Boolean lists; the executable models compare finite lists with separate integer/bit-count oracles.

## Run the finite models

With Python 3 and a Rust compiler on PATH, run `python3 examples/check.py`. It compiles Rust with warnings denied, runs both models, and verifies exact output parity. Expected output:

```text
approval count example=2; split fixtures=98305
```

The fixture count includes all split positions of each Boolean list of length 0 to 12. No claim is made that those tests alone prove the implementations for arbitrary input length.

## Build and check the native proof

Use HOL4 Trindemossen-2 and Poly/ML 5.9.1, not HOL88. With the prover installed and its executable directory on PATH:

```bash
cd examples/hol4
Holmake
```

The native build was verified on December 21, 2026. It generated archivecountTheory with the two theorem values `approved_count_append` and `approved_count_sample`. [Pinned toolchain build notes](examples/HOL4-BUILD.md).

The proof of count additivity holds for the HOL function as defined. Linking this theorem to arbitrary implementation code requires a refinement or equivalence proof that is not included here. To understand why, revisit [model truth versus derivation](part3.md#study-section-model-truth-versus-derivation) and the [arithmetic proof](part5.md#study-section-arithmetic-proof-by-reuse).
