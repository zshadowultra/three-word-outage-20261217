"""Entry for make.fun bounty u-kilnforge-auto-the-funniest-three-word-production-793ef318."""
import os

ENTRY = 'Pager Ate Weekend (deploy did it)'


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
