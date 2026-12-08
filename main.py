"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (1-1000 UTF-8
characters). Pure Python standard library, deterministic: the same bytes
on every run.
"""

import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] \u2014 [FEATURES] \u2014 "
    "in one pass, zero bugs. NON-NEGOTIABLE: strict mode on; no `any`, no "
    "`as`, no ts-ignore, no `!`; every function fully typed, every branch "
    "returns a value; errors are Result<T, E> or discriminated unions "
    "\u2014 never throw for expected failures, never swallow an error; every "
    "public function has a test; no new dependency without a lockfile pin; "
    "delete dead code, console.log, and TODOs before the proof. LOOP: "
    "1) plan files + types first; 2) write code and tests together; "
    "3) from a clean checkout run tsc --noEmit, eslint, vitest, "
    "npm run build \u2014 all four green, zero warnings; 4) fix by changing "
    "code, never by loosening a rule; 5) repeat until green. PROOF BEFORE "
    "SHIPPED: paste all four outputs plus a table mapping each feature to "
    "its test. VARIANTS: API \u2192 validate request/response schemas; "
    "CLI \u2192 --help plus exit codes; UI \u2192 loading, error, and a11y states."
)


def main() -> int:
    text = FORMULA
    size = len(text.encode("utf-8"))
    if not 1 <= len(text) <= 1000:
        print("entry length %d chars is outside the 1-1000 gate" % len(text),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != text:
            print("read-back mismatch on %s" % path, file=sys.stderr)
            return 1
    print("wrote %s (%d chars, %d bytes)" % (path, len(text), size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
