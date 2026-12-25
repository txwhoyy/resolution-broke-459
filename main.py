import os

ENTRY = "My resolution was no phone in bed. At 12:04 a.m. on Jan 1, under the duvet, I googled 'how to sleep without a phone' — on my phone."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
