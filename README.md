# Introduction to HOL

Independent companion to *Introduction to HOL: A Theorem Proving Environment for Higher Order Logic*, edited by M. J. C. Gordon and T. F. Melham (Cambridge University Press, 1993; ISBN 0-521-44189-7).

**Scope:** the [editor's overview](https://www.cs.ox.ac.uk/tom.melham/pub/Gordon-1993-ITH.html) establishes five parts and two appendices. This guide preserves that published part order. Chapter and subsection headings have not been verified; every “Study section” is an original teaching subdivision, not the printed contents. The historical book describes HOL88. The runnable theorem example is explicitly for modern HOL4, not the historical system.

- [Read in order](CHAPTERS.md).
- [Run the Python, Rust and HOL4 lab](examples.md).
- [Review edition evidence and sources](REFERENCES.md).
- To use the searchable reader locally, start `python3 -m http.server 8000` in this repository and open `http://localhost:8000/`.

![From a claim to checked proof](assets/proof-flow.svg)

The aim is to understand why the theorem type, logical semantics, library dependencies, and proof tactics matter. The guide uses a modest counting invariant to demonstrate the difference between a checked mathematical theorem and finite implementation tests.
