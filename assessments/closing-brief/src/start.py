"""Copy the lab templates into lab-output/ so you can complete them.

    python3 src/start.py            (will not overwrite existing files)
    python3 src/start.py --force
"""
import os
import shutil
import sys

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    force = "--force" in sys.argv
    src, dst = os.path.join(LAB, "templates"), os.path.join(LAB, "lab-output")
    os.makedirs(dst, exist_ok=True)
    for name in sorted(os.listdir(src)):
        target = os.path.join(dst, name)
        if os.path.exists(target) and not force:
            print("kept existing %s" % target)
            continue
        shutil.copy(os.path.join(src, name), target)
        print("created %s" % target)
    print("Complete every <<fill>> marker, then run: python3 tools/validate_lab_output.py --output-dir lab-output/")


if __name__ == "__main__":
    main()
