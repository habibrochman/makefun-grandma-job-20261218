"""Explain Your Job to Grandma in One Line.

Chosen job: data privacy officer, zero hits in a 100-line field
sample saturated with data analysts, cloud engineers, AI trainers,
prompt engineers, cybersecurity and influencers. The priest with a
shredder at confession makes forced forgetting concrete and absurd
while the job itself stays plain: companies must forget your
secrets. Gate: one sentence, at most 25 words (this line: 21).
"""

import os

LINE = (
    "Grandma, I'm a data privacy officer: I make companies "
    "forget your secrets, like a priest who brings a shredder "
    "to confession."
)

assert 1 <= len(LINE.split()) <= 25, len(LINE.split())
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.endswith("to confession.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
