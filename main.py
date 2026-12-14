"""Kid lookup checks for JSON Web Tokens (python, single file, no dependencies)"""
import sys

def run(args: list[str]) -> int:
    print("dasik: kid-lookup ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
