# Part I · First steps and worked reasoning

This part introduces the use of HOL before the details of ML and logic. A published overview identifies three worked themes in the introduction: circuit parity, propositional normalization and the binomial theorem. The sections here illustrate those themes with new examples and do not reproduce the book's chapter boundaries.

## Study section: The goal and the theorem

Suppose two archive workers count accepted records in disjoint batches. The specification is that adding their counts gives the count over the concatenated batch. First write a mathematical relationship, then turn it into a theorem statement; avoid making the code itself the only specification. Our [archive-count proof](examples.md) uses booleans to represent recorded acceptance. The theorem statement says:

```text
∀front back. count(front ++ back) = count(front) + count(back)
```

A goal is an obligation that may remain open. A theorem is a conclusion constructed by valid inference. Seeing the intended formula in the editor does not mean it has been proved. Seeing a few values printed by an evaluator does not close a universally quantified goal.

## Study section: A hardware-sized claim

For a two-input XOR gate, a useful spec is that its Boolean output is true exactly when the number of true input bits is odd. The four rows can be enumerated; an XOR chain over an arbitrary list suggests a stronger statement involving the parity of the concatenated inputs. Prove the list version by splitting off the head and using the inductive hypothesis. Then specialize it to the gate chain of length four.

Why use the general claim? A change in the number of inputs need not cause an exponential increase in proof work. Nonetheless, a theorem about Boolean expressions alone does not show that a clocked implementation meets timing, reset, or event-order requirements. Model those explicitly if that is the design contract.

## Study section: Certified normalization

A normalization routine reduces logical syntax to a useful form, for example by rewriting double negation and constant operands. The engineering trick is to let the fast routine propose an expression while a proof-producing procedure establishes equivalence with the original. If the routine proposes T as the normal form of an arbitrary variable, the proof check fails. Efficiency of the routine and soundness of the checker are separate concerns.

Test both cases: a legitimate simplification of NOT NOT p to p, and a tempting but false rewrite of p OR q to p. The second should be rejected or leave the goal unproved, not merely produce a less simplified answer.

## Study section: Choose the correct algebra

The expansion of (a+b)^2 uses distributivity. Combining the middle terms into 2ab additionally needs multiplication to commute for a and b. In a concrete ring of matrices, ab and ba can differ even if addition is commutative. So a statement intended for natural numbers should not be generalized to every ring without reviewing its assumptions.

For every theorem, list its required laws. Try weakening one: if the statement is false, construct a counterexample before changing the proof. The lesson is not a reconstruction of the textbook's binomial proof; it is an exercise in selecting the right abstraction.

[Next: the meta-language](part2.md)
