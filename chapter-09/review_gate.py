import json
import sys

def passes(path):
    try:
        with open(path, encoding="utf-8") as f:
            result = json.load(f)
        return (isinstance(result, dict)
                and set(result) == {"verdict", "findings"}
                and result["verdict"] == "PASS"
                and isinstance(result["findings"], list)
                and all(isinstance(x, str) for x in result["findings"])
                and not result["findings"])
    except (OSError, ValueError):
        return False

if __name__ == "__main__":
    valid = len(sys.argv) == 2 and passes(sys.argv[1])
    print("PASS" if valid else "BLOCKED")
    sys.exit(0 if valid else 1)
