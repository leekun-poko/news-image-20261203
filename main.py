"""Entry point for the 3 December 2026 world-news image entry.

The scoring sandbox runs this program with the repository mounted
read-only, no network, and a writable output directory.  So this file
deliberately does only one thing, using only the standard library:
copy the pre-rendered ``entry.png`` that lives beside it into the
output directory.  All drawing happens beforehand in ``picture.py``
(which needs Pillow); nothing is drawn, downloaded or written here
except the final image file itself.

Output directory resolution, in order:
1. the ``MAKEFUN_OUTPUT_DIR`` environment variable,
2. the first command-line argument,
3. ``/output``.
"""

import os
import shutil
import sys


def resolve_output_dir(argv):
    """Return the directory the entry image must be written to.

    Kept separate from main() so the resolution order stays easy to
    check against the sandbox contract at a glance.
    """
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return from_env
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return "/output"


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    # A stale file from an earlier run may sit in the output directory
    # with read-only permissions; clear it so the copy cannot fail.
    if os.path.exists(target):
        try:
            os.chmod(target, 0o644)
            os.remove(target)
        except OSError:
            pass
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
