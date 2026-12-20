"""Copy the guard dog entry image to the output folder.

The entry image lives beside this script as entry.jpg. Running this
program places a copy at /output/entry.png so it can be picked up
as the submitted artifact. If the output folder is not writable,
the program reports the problem instead of crashing.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    destination = "/output/entry.png"

    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(source, destination)
    except OSError as error:
        print(f"could not write output: {error}")
        return

    size = os.path.getsize(destination)
    print(f"entry.png written: {size} bytes")


if __name__ == "__main__":
    main()
