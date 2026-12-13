"""Write the wallet's one-line Yelp review to /output/entry.txt.

The joke: a tired two-star wallet, its lining held together by hope and
a $0.37 gift card, watches its owner buy a second wallet to 'organize'
it while an unused $14.99 gym app quietly auto-renews. The sting is
fond rather than furious -- it closes with a polite plea, "Sir, I am
right here," as if the wallet were a neglected regular hoping to be
noticed at its own table.
"""

import os

LINE = "★★☆☆☆ Lining held by hope and a $0.37 gift card, yet he bought a second wallet to 'organize' me while an unused $14.99 gym app auto-renews. Sir, I am right here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
