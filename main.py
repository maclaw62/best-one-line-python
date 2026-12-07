"""Best One Line of Python: a recursive list flattener in a single line.

The entry line flattens arbitrarily nested lists with no imports, no
helper function and no assignment -- just a self-applying lambda standing
in for recursion. Verified to run: it turns [[1, [2, [3, 4]]], 5] into
[1, 2, 3, 4, 5].
"""

import os

ONE_LINER = (
    "print((lambda f: f(f, [[1, [2, [3, 4]]], 5]))"
    "(lambda s, x: [v for i in x for v in (s(s, i) "
    "if isinstance(i, list) else [i])]))"
)


def show_the_line() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ONE_LINER + "\n")
    print(ONE_LINER)  # the entry: one line of Python, nothing else


if __name__ == "__main__":
    show_the_line()
