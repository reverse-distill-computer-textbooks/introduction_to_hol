# Part III · The logic and its foundations

The editor identifies Part III as the mathematical logic supported by HOL. The additional [Gordon/Pitts overview](https://www.cst.cam.ac.uk/~amp12/papers/hols/HOLPaper.pdf) is an adapted summary, not a facsimile of the book or proof of its exact subheadings.

## Study section: Types and terms

HOL uses a typed lambda calculus. A type can represent booleans, natural numbers, lists, or a function space. Terms denote values at those types. Application maps a function and an argument of the appropriate type to a result. Abstraction names a parameter and describes a function's body. Predicates are functions ending in the Boolean type.

For example, P : num → bool can test natural numbers. The quantified statement that every input satisfies P is itself a Boolean proposition. Quantification over P is higher-order because P is a function. It is not just quantification over numbers.

Bound-variable names are not mathematical content: renaming a bound parameter consistently preserves meaning. Substitution must avoid accidentally binding an otherwise free variable; this is why term construction is a delicate operation rather than a textual search-and-replace.

## Study section: Model truth versus derivation

A semantics assigns interpretations to the type and constant symbols and evaluates a term in an environment for its free variables. A proof system describes permissible inference steps. The result we want is soundness: derivability implies truth under the appropriate interpretations of the assumptions. This is not a claim that every semantically valid formula in every intended interpretation has a mechanical decision procedure.

A theorem can be viewed as Γ ⊢ p, where Γ collects hypotheses and p is the Boolean conclusion. The same conclusion with extra hypotheses can be much weaker. For instance, assuming the very property you intend to prove yields no independent implementation guarantee. Inspect hypotheses and definitions when reviewing a certificate.

## Study section: Equality, implication, and classical choice

Equality is typed; writing equality between terms of incompatible types is not well formed. Implication expresses a conditional relationship between propositions. From p and p ⇒ q, a valid inference produces q. Existential choice in classical HOL can designate some satisfying element when one exists. It is not an executable search algorithm and does not promise which witness is returned.

For engineering applications specify uniqueness when the implementation needs a unique response. Merely proving existence does not tell the executor how to compute the result. Similarly, the logic's functions are total; represent a possibly failing operation using an option or an explicit relation rather than silently pretending it always has an operational result.

## Study section: Definitions, theories, and assumptions

A theory contains type and constant declarations and established relationships, with dependencies on other theories. A well-formed definition introduces a new name for an existing expression. Definitional extension is designed not to introduce new claims about older symbols without justification. Type definitions require proof of nonemptiness of the intended representing subset.

An assertion added as an axiom has a different status from a theorem proved using definitions and existing results. Review every custom axiom and record why it is warranted. In an inconsistent theory any proposition follows, so theorem names and green checkmarks are not adequate evidence by themselves.

## Study section: Induction as a proof obligation

To prove a property of all finite lists, establish the empty case and show that one additional element preserves the property. For the approved-count example, the base case follows from counting an empty list. The step separates the contribution of the head, then uses equality for the tails. The supplied HOL4 proof instead reuses already-proved append lemmas, which encapsulate that structural work.

Testing all lists through length 12 is not a proof of the length 13 case or all larger lists. Conversely, the theorem cannot prove that a Python or Rust implementation matches the HOL definition without an additional relation between the implementation and model.

[Next: the system interface](part4.md)
