"""Bitcoin Next Friday: one number, one reason.

Call: BTC $50,120 on Friday, Dec 18. US triple witching lands the
same day as a 30,830 BTC Deribit expiry with $52,000 max pain,
pulling spot up into the $50,000 strike.
"""

import os

LINE = (
    "BTC $50,120 on Friday, Dec 18: triple witching meets a "
    "30,830 BTC Deribit expiry with $52,000 max pain, pulling "
    "spot up into the $50,000 strike."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
