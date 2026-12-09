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


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
