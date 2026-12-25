# Part IV · Representing logic in the system

Part IV concerns the interface connecting HOL's logical constructs with its ML-based environment. The notes use contemporary HOL4 as a separate, executable example.

## Study section: Parse, type-check, and print

A quoted logical expression begins as syntax for the object language and is translated into term data. Type inference must assign consistent types to variable occurrences and application arguments. The pretty-printer then presents the term in readable form. Neither a successful parse nor a well-typed proposition is proof of that proposition.

A diagnostic exercise is to distinguish three failures: an unbalanced delimiter, addition applied to a Boolean, and a perfectly well-typed proposal that 0 = 1. The first fails to parse, the second to type-check, and the third is a legitimate proposition that cannot be derived without false premises in the intended arithmetic theory.

## Study section: Building and saving theories

Theory scripts define symbols, import dependencies, and register named theorems. The [native example](examples/hol4/archivecountScript.sml) declares an archive-count theory using the list and arithmetic libraries. The build system produces theory artifacts used by later proof scripts.

Saving a proved theorem lets another development reuse it as a lemma. Pin the exact tool release, imported theories, and source of the theorem. A successful import by itself does not identify whether a local file supplied an unintended alternative lemma.

## Study section: Types, recursion, and representations

A datatype package can generate constructors and structural induction principles from accepted definitions. Use it to give legal states explicit shapes: an immutable queue can be represented by a list, while a concrete ring buffer contains an array and indices. Their types are different and so are their representation invariants.

Define an abstraction from ring-buffer state to list content. Prove the enqueue and dequeue operations preserve that relation when their preconditions hold. Do not claim structural equivalence from the fact that two unrelated programs pass identical short tests. This style helps separate an abstract functional property from implementation details that need additional proofs.

## Study section: Names, libraries, and proof maintenance

Logical constants with similar printed names may come from different theories. Record the intended namespace and use the correct lemma. A proof that relies on a broad simplifier may break if the simplification set changes. A short, explicit list of required facts makes the theorem easier to maintain.

When a dependency is updated, rebuild the proofs from their sources. If a proof needs a new lemma, recheck the original theorem's statement and assumptions before accepting the patch. Treat a changed definition as a semantic change even if it leaves the theorem name untouched.

[Next: theorem proving techniques](part5.md)
