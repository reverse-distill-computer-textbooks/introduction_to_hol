# Part II · Programming the proof process in ML

The editor identifies Part II as the introduction to ML. The historical HOL88 dialect differs from the Standard ML used in HOL4. The following examples are teaching pseudocode or modern SML-style snippets, not claimed historical syntax.

## Study section: Values, functions, and immutable lists

An ML list is immutable. Structural pattern matching exposes either the empty list or a head and tail. The count operation can be written as a fold, which is useful because the control structure is reused.

```sml
fun count [] = 0
  | count (x::xs) = (if x then 1 else 0) + count xs
```

A programmer can replace explicit recursion with a higher-order function without changing the meaning. That is also the organization of many proof tools: a generic traversal applies a proof rule to the appropriate syntax layer.

## Study section: Type inference and polymorphism

Consider a function that returns its argument unchanged. Its type can be understood as A → A for any type A. That does not mean a caller may pass an integer to a function that specifically expects a Boolean. Within HOL's meta-language, the ML type records which sort of program object a function consumes; within the modeled logic, a second type system governs the formula in that object.

An ML value representing a HOL term can contain a natural-number term or a Boolean term. ML may give both the same program type, such as term. The HOL term constructor or type checker still distinguishes them. Confusing those two layers makes theorem-prover plugins fragile.

## Study section: Closures and combinators

A function may capture an existing predicate or rewrite rule and return another function. Imagine a procedure that accepts a list of rewrite rules, then returns a routine specialized to those rules. A caller can reuse that result on many goals instead of rebuilding the rules every time. A tactical does similar work on proof tactics: it accepts existing tactics and builds a new one.

Distinguish function composition from sequencing stateful effects. A composition that reorders transformations may be safe for independent pure computations and wrong for operations that save state or consume a goal.

## Study section: Exceptions and search failure

A tactic may fail because it is inapplicable. Treat this as recoverable control flow, not a theorem. One branch of a proof search can try a direct rewriting tactic and another attempt induction, but neither may manufacture a proof on failure. Unbounded repetition is risky when a tactic can succeed without changing a goal.

Record the starting goal and check whether an iteration actually reduced the intended measure. Set a budget for exploratory search; a timeout should leave an open obligation rather than mark it as established.

## Study section: An abstract proof value

A useful implementation boundary is the abstract data type for theorems. Client code can ask for a theorem from a lawful inference operation, inspect the resulting conclusion, and combine it with another theorem. It cannot simply call a constructor that accepts any proposition and stamps it proved.

This boundary is analogous to a module that exposes a validated record type but hides its constructor. The invariant still depends on the correctness of the implementation and its trusted operations. Unsafe code, unjustified axioms or bugs in those operations are not fixed by writing a type signature.

[Next: the logic](part3.md)
