# FactHash — current examples (Python 3)
# Copyright 2011-2026 Bobby Kramer
# Licensed under the Apache License, Version 2.0 — see LICENSE and NOTICE
#
# Each example below is independent. In __main__, uncomment the ones you want.
#
# Full mathematical proof suite:
#   py -3 FactHash_Tests.py --quick
#
# Interactive:
#   >>> from FactHash import FactHash
#   >>> h = FactHash()
#   >>> h.facthash_digest_string("hello")

from FactHash import FactHash


# ---------------------------------------------------------------------------
# 1) String digest
# ---------------------------------------------------------------------------
def example_string() -> None:
    h = FactHash()
    msg = "This is a test str!"
    ret = h.facthash_digest_string(msg)
    print(f"string {msg!r}")
    print(f"{len(ret) * 4} Bit hash returned below:")
    print(ret)


# ---------------------------------------------------------------------------
# 2) Single number digest
# ---------------------------------------------------------------------------
def example_nums() -> None:
    h = FactHash()
    n = 6912
    ret = h.facthash_digest_number(n)
    print(f"number {n}")
    print(f"{len(ret) * 4} Bit hash returned below:")
    print(ret)


# ---------------------------------------------------------------------------
# 3) File digest (needs the file on disk)
# ---------------------------------------------------------------------------
def example_file() -> None:
    h = FactHash()
    path = "README.md"
    ret = h.facthash_digest_file(path)
    print(f"file {path!r}")
    print(f"{len(ret) * 4} Bit hash returned below:")
    print(ret)


# ---------------------------------------------------------------------------
# 4) Repeated character strings: 'a', 'aa', 'aaa', ...
# ---------------------------------------------------------------------------
def example_chars() -> None:
    h = FactHash()
    limit = 20
    s = "a"
    print(f"chars: 'a'.. ({limit} times)")
    for _ in range(limit):
        print(h.facthash_digest_string(s))
        s = s + "a"


# ---------------------------------------------------------------------------
# 5) Consecutive numbers: 1, 2, 3, ...
# ---------------------------------------------------------------------------
def example_num_range() -> None:
    h = FactHash()
    limit = 20
    print(f"nums: 1..{limit}")
    for i in range(1, limit + 1):
        print(i, h.facthash_digest_number(i))


# ---------------------------------------------------------------------------
# Run: uncomment the examples you want
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    example_string()
    example_nums()
    example_file()
    example_chars()
    example_num_range()
