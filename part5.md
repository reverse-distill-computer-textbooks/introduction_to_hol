# Part V · Constructing theorem proofs

The editor describes Part V as the proof infrastructure. The original study sections here distinguish primitive reasoning from convenience tools and focus on reusable proof construction.

## Study section: Forward inference and proof-producing transformations

Bottom-up proof building begins with facts and uses inference operations that produce new theorems. A conversion is a particularly practical abstraction: given an expression e, it produces a theorem e = e′ for a transformed expression e′. Combining conversions can rewrite many parts of a larger term. If the conversion is wrong, it must either fail or produce a different, valid equality, rather than falsely certifying the desired output.

For a simple example, a conversion can certify that not(not p) equals p. A second transformation might simplify p ∧ T to p. Their combination constructs a proof of equality for the original expression, not just a replacement string.

## Study section: Backward reasoning with goals and tactics

Top-down reasoning starts with an obligation and reduces it into subgoals, together with a method that can reconstruct a theorem for the initial obligation once the subgoals are proved. A tactic for conjunction, for example, may create separate p and q subgoals. The validating function combines their proofs.

The distinction matters when writing automation: generating weaker or irrelevant subgoals without a proper validation function does not establish the original goal. A goal-state display saying “no subgoals” is meaningful only through the proof mechanism that connects those steps to the theorem.

## Study section: Tacticals and strategy

A tactic-combining operator can sequence work, choose an alternative after failure, or map a tactic over newly produced subgoals. Use deterministic simplification for a predictable first step, then inspect the remaining goal to choose a domain-specific lemma. A large blind search may be slower and harder to debug than a small set of well-chosen transformations.

Measure both elapsed proof time and the number of obligations remaining. A tactic that makes a difficult goal unreadably large can cost more than one that leaves the original unchanged. Record failure so an engineer can distinguish a search limitation from an incorrect specification.

## Study section: Arithmetic proof by reuse

The supplied archive-count theorem asks for a relationship over all Boolean lists. The script unfolds approved_count, distributes filtering over concatenation, and applies the length-of-append theorem:

```sml
Theorem approved_count_append:
  !front back.
    approved_count (front ++ back) =
    approved_count front + approved_count back
Proof
  simp [approved_count_def, FILTER_APPEND_DISTRIB, LENGTH_APPEND]
QED
```

The library lemmas encode the essential reasoning; this is not a brute-force enumeration. A separate EVAL_TAC proof checks one fixed mixed batch. In contrast, the Python/Rust tests enumerate a finite set of illustrative inputs. Both are useful, but these are different kinds of evidence.

## Study section: Review the verified boundary

In an RTL workflow, one might use HOL to prove an abstract queue invariant and a hardware simulator to test a concrete implementation. Before calling that RTL proved, establish a mapping of hardware traces or cycle states to the abstract transition relation. Include reset state, simultaneous events and bit-width arithmetic in that mapping. It is normal to have a proof of an abstract property without that refinement proof yet.

[Run the proof and executable analogues](examples.md)
