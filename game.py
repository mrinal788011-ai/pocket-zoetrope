"""Preview three original terminal sprite loops."""
import argparse
import sys
import time

LOOPS = {
    "blink": ["( o.o )", "( -.- )", "( o.o )", "( o.o )"],
    "sprout": ["   .   ", "   |   ", "  (|   ", "  (|)  "],
    "hop": ["\n\n  (o)  ", "\n  (o)  \n", "  (o)  \n\n", "\n  (o)  \n"],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("loop", choices=LOOPS, nargs="?", default="hop")
    parser.add_argument("--fps", type=int, choices=range(1, 25), default=6)
    parser.add_argument("--strip", action="store_true", help="print poses side by side")
    args = parser.parse_args()
    frames = [pose.split("\n") for pose in LOOPS[args.loop]]
    height = max(map(len, frames))
    if args.strip or not sys.stdout.isatty():
        for row in range(height):
            print(" | ".join((frame[row] if row < len(frame) else "").center(9)
                             for frame in frames))
        return
    try:
        for _ in range(4):
            for frame in frames:
                print("\033[2J\033[H" + args.loop.upper())
                print("\n".join(frame), flush=True)
                time.sleep(1 / args.fps)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
