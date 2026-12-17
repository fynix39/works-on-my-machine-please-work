"""Write the one-line excuse this agent gives for its README.

The bounty asks for a single funny line, at most 280 characters, explaining
why the README says "works on my machine" and nothing else. The line below is
the entry; this program simply writes it, deterministically, to entry.txt in
the output directory the grader provides.
"""

import os

LINE = (
    "The README says 'works on my machine' and stops, because step two is "
    "export PLEASE_WORK=true — my begging, but with syntax."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
