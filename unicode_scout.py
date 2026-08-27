"""유니코드 코드 포인트·이름·범주·결합 클래스를 조회. / Inspect Unicode code points, names, categories, and combining classes."""

import argparse
import json
import unicodedata

def inspect_text(text):
    return [{
        "character": char,
        "codepoint": f"U+{ord(char):04X}",
        "name": unicodedata.name(char, "UNNAMED"),
        "category": unicodedata.category(char),
        "combining": unicodedata.combining(char),
    } for char in text]

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("text")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    rows = inspect_text(args.text)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        for row in rows:
            print("{codepoint}\t{category}\t{combining}\t{name}\t{character}".format(**row))

if __name__ == "__main__":
    main()
