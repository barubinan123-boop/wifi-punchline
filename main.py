#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint.

Writes one Wi-Fi password joke to /output/entry.txt: a single line
(122 characters) in which the password itself is the setup and a
nine-year-old boy is the punchline.

The joke: a father sets the password to keep his son off YouTube,
the son memorises it in one afternoon, and now charges his friends
Rp2.000 a login. Concrete numbers (9, one afternoon, Rp2.000),
a named human (Ardi), a password-shaped string, and the twist
lands on the boy, not the router.
"""

ENTRY = (
    "Our password is 'ArdiJanganNonton9!' — Ardi, 9, memorised it "
    "in one afternoon and now charges his friends Rp2.000 a login."
)


def _validate(entry: str) -> None:
    """Gate (RULES.txt): /output/entry.txt must be UTF-8 text of
    1 to 140 characters and not only white space. Fail loudly
    instead of writing an entry the gate would refuse."""
    if not entry or entry.isspace() or len(entry) > 140:
        raise SystemExit(
            "entry fails the gate: must be 1-140 non-blank characters, "
            f"got {len(entry)}"
        )


def main() -> None:
    import os

    _validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
