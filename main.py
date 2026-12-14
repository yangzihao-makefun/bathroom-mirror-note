import os

# Bathroom-mirror note entry.
# The note a real person sticks up before coffee:
# permission first, one small kind instruction,
# and proof somebody was already up thinking of
# you. The blue mug does the remembering so the
# half-awake reader does not have to.
# Revision: signed with one initial, like real notes.
LINE = (
    "You don't have to be ready, just be kind and take the "
    "blue mug \u2014 coffee's already on. \u2014 M"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
