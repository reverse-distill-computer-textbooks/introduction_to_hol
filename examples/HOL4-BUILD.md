# Reproducing the modern HOL4 proof

Verified versions: HOL4 Trindemossen-2, Poly/ML 5.9.1. The historical HOL88 release was not executed.

Use the [pinned HOL4 source](https://codeload.github.com/HOL-Theorem-Prover/HOL/tar.gz/refs/tags/trindemossen-2) and [Poly/ML source](https://codeload.github.com/polyml/polyml/tar.gz/refs/tags/v5.9.1). Extract into hol and poly directories in a writable working directory.

1. In Poly/ML, configure with a local installation prefix, then build and install (`make -j8` and `make install`).
2. Add the prefix's bin directory to PATH and its lib directory to LD_LIBRARY_PATH and LIBRARY_PATH.
3. In HOL source, run `poly < tools/smart-configure.sml` and `bin/build -j 8`.
4. Run that HOL distribution's `bin/Holmake` inside the guide's examples/hol4 directory. Check the generated theory signature for both named theorems.

On the tested Debian host, an older Poly/ML C++ translation unit included a Linux C header using C11 _Static_assert. A local, narrowly scoped compatibility workaround in libpolyml/elfexport.cpp defined _Static_assert to static_assert immediately before the include of asm/elf.h, and undefined it immediately after. This does not alter the HOL proof script or its logic. Apply only if that build failure occurs.

The Dec 21 run exited successfully and exposed approved_count_append and approved_count_sample as thm values.
