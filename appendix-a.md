# Appendix A · Working reference notes

The published overview describes the first appendix as selected reference material. This companion is a small original checklist rather than a reproduction of the historical function catalog.

## Study section: Look up a function at the right level

| What you need | Which interface to consult |
| --- | --- |
| Transform an ML list | Language reference or Standard ML library |
| Construct a Boolean HOL term | HOL term/type API |
| Rewrite a theorem | HOL rule or conversion API |
| Simplify a goal | HOL tactic documentation |
| Import a proved result | The appropriate theory and its dependencies |

An ML function and a logical constant may share a spelling but inhabit different layers. Search the current prover manual for the actual signature; do not copy a signature from a different historical dialect.

## Study section: Debugging a proof script

First record the exact proposition the parser produced. Inspect type errors and rewrite inputs. Next isolate the first tactic that leaves the unexpected obligation, not just the last line that fails. Try the minimal lemma in a separate theory script. Finally rerun the build from clean sources. Avoid editing the theorem into an easier but different claim merely to achieve a successful build.

## Study section: Versioned reference

Use the [HOL4 release distribution](https://github.com/HOL-Theorem-Prover/HOL/tree/trindemossen-2) for the modern script here. Its syntax differs from original HOL88. The historical documentation is a separately labeled source in [references](REFERENCES.md).

[Next: using libraries](appendix-b.md)
