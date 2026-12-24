"""One Image: Dog Pretending It Never Touched the Sofa Cushion.

Copies the bundled 1024x1024 entry image to the output directory.
The golden retriever in the picture is completely innocent.
The exploded sofa cushion behind him is a mystery to everyone.
"""

import os
import shutil
import sys


def output_dir():
    """Return where the grader expects entry.png to land."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output"


def source_image():
    """Locate entry.png beside this file, wherever the repo is mounted."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    destination_dir = output_dir()
    try:
        os.makedirs(destination_dir, exist_ok=True)
    except OSError:
        # The output directory may already exist read-only for mkdir;
        # the copy below is the real test.
        pass
    destination = os.path.join(destination_dir, "entry.png")
    try:
        shutil.copyfile(source_image(), destination)
    except OSError:
        # Fall back to a byte copy if metadata copying is refused.
        with open(source_image(), "rb") as source:
            data = source.read()
        with open(destination, "wb") as target:
            target.write(data)
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
