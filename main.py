# Yelp structure (stars, ambiance, service, ordered) gives instant review framing.
# Specifics carry the joke: 2:13 a.m. waffle maker used once, month nine of unopened Headspace.
# Closing twist stays warm: the wallet would not return, yet it lives in his pocket.
import os

ENTRY = "★★☆☆☆ Ambiance: warm left butt cheek. Service: I pay for everything. Ordered: 2:13 a.m. $54 mini waffle maker (used once), month nine of unopened Headspace. Would not return; I live in his pocket."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
