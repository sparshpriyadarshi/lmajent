#!/usr/bin/python3
import argparse
def main():
    parser = argparse.ArgumentParser(description="VowelCounter")
    parser.add_argument("input_string", type=str, help="ascii string")
    args = parser.parse_args()

    input_string = args.input_string
    count = 0
    for ch in input_string:
        # Fix by lmajent: lowercase each char so uppercase vowels are counted too
        if ch.lower() in ["a","e","i","o","u"]:
            count += 1

    print(f"Number of vowels in '{input_string}': {count}")
    return

if __name__ == "__main__":
    main()
