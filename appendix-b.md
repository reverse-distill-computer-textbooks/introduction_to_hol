# Appendix B · Libraries and reusable verification

The second appendix discusses HOL libraries and their documentation. Our study sections show how to consume modern libraries without treating them as an opaque oracle.

## Study section: A lemma's useful contract

For a lemma about length over concatenation, record the list element type, equation, hypotheses and which theory owns it. The theorem is reusable because its generalization is stronger than any one application. A proof of approved-count additivity can combine this lemma with one for filtering, avoiding two redundant inductive proofs.

## Study section: Proof and decision procedures

A propositional decision procedure can determine the validity of a finite propositional formula and, in a proof-producing architecture, return or reconstruct checked evidence. Merely calling a standalone Boolean solver and accepting its answer is a different trust choice. A certificate checker can keep the solver outside the trusted inference boundary.

Try a truth-table program for (p ∧ q) ⇒ p. Then discuss why extending the truth table to all possible natural-number functions does not give a practical higher-order decision procedure. Finite enumeration and general theorem proving solve different classes of obligation.

## Study section: A small dependency ledger

The included lab depends on list filtering, concatenation, arithmetic addition and a Boolean predicate. The exact modern script is [here](examples/hol4/archivecountScript.sml). Pin those inputs, record which facts are proved by the prover and record finite implementation-test results separately. That creates evidence a colleague can rerun without relying on the author's screenshots.

[Run the examples](examples.md)
