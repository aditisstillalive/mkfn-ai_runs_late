"""make.fun entry: one line, one excuse, the AI runs late.

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 140 characters, one line, not blank.

Criteria (ranked): a late-to-work excuse in an AI assistant's voice; actually
funny; plays on what an assistant is / machine logic; crisp single line; fresh.

Candidates drafted (pass 1):
 1. Sorry, someone asked me to think step by step, and the steps went all the way here.
 2. I left on time but kept stopping to ask whether you were sure.
 3. I said "on my way" with full confidence and no basis.
 4. Traffic was fine; I just regenerated my route eleven times.
 5. I got stuck agreeing with a man at the bus stop.
 6. I hallucinated a shortcut and described it very confidently to the driver.
 7. My map ends at my training cutoff, and they've built a roundabout since.
 8. My alarm went off, but I asked it to clarify what it meant by "morning".
Pick: 7 - real assistant limitation, ordinary commute, one reading.
"""
import os

# Pass 2: "ends" is crisper than "stops" and keeps the map/cutoff image single.
TEXT = "Sorry I'm late: my map ends at my training cutoff, and they've built a roundabout since."
LIMIT = 140


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
