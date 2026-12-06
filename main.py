# Indonesia in One Line — make.fun entry
# A program that writes one line promoting Indonesia to the world.
import os

LINE = "Bali's beaches are the postcard, but it's the 6 a.m. nasi goreng from a street cart in Yogyakarta — eaten cross-legged while the city wakes up — that will make you book a flight to Indonesia."

assert 1 <= len(LINE) <= 280, "line must fit the 280-character gate"
assert "\n" not in LINE and LINE.strip() == LINE, "entry must be one non-blank line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "round-trip mismatch"
    assert 1 <= len(written) <= 280, "written entry must fit the gate"
    print(LINE)


if __name__ == "__main__":
    main()
