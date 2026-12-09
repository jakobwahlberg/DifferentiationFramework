"""The differentiation framework as code, built 8 Dec 2026 from RULES-COMPLETE.md.

    constants  - the exact numbers, built as the synthesis builds them; blueprint and instance as separate types
    structure  - Node, Act, Joint, Configuration, the twelve Events and the log of what each run carries
    statement  - RunStatement: the checks of 2-KEEP-IN-MIND built in; run() refuses without them and without the go
    rules      - every rule the code uses, by its row in RULES-COMPLETE.md

Nothing here computes an atom. It is the toolbox a stated run is built from.
"""
