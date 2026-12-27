# The excuse reframes dozing off as a device feature: "power-saving mode."
# The second half pretends full attention was kept despite closed eyes.
# The punchline is selfish relief: someone else volunteered, so the nap cost nothing.
import os

LINE = "Sorry, I was just in power-saving mode — but don't worry, I still heard someone else volunteer."


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
