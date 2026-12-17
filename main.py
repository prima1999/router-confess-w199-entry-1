import os

PARTS = [
    "I don't drop at 11:58 because I'm broken;",
    " I drop because you've said 'one more episode' since 2019",
    " and somebody in this house has to enforce bedtime.",
]


def confess():
    os.makedirs("/output", exist_ok=True)
    line = "".join(PARTS)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(line)


if __name__ == "__main__":
    confess()
