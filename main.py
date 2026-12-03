"""Sell sunscreen to a vampire: SPF 100 and a sunrise after 400 years."""
import os, sys
ENTRY = "Vampire-tested sunscreen, SPF 100: one coat at dusk and you can watch a sunrise on the beach instead of hearing about it for 400 years."
MAX_LEN = 199
REQUIRED_PARTS = ("Vampire-tested sunscreen", "SPF 100", "sunrise on the beach")
CLOSING = "."
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(text):
    """Check the pitch is non-blank, within length, and clean UTF-8."""
    if text.strip() == "": reject("pitch is blank")
    if len(text) > MAX_LEN: reject(f"pitch runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in text): reject("pitch carries a control character")
    try: text.encode("utf-8")
    except UnicodeEncodeError: reject("pitch is not UTF-8 encodable")
def validate_marks(text):
    """Check every required part is present and the pitch closes cleanly."""
    for part in REQUIRED_PARTS:
        if part not in text: reject(f"pitch must keep {part}")
    if not text.endswith(CLOSING): reject("pitch must close with a period")
def check_entry(text):
    """Run shape and mark checks in order; the first failure rejects."""
    validate_shape(text); validate_marks(text)
def emit(path):
    """Write the expected entry bytes to path."""
    with open(path, "wb") as fh: fh.write(EXPECTED)
    return EXPECTED
def confirm(path, expected):
    """Read the written file back and require an exact byte match."""
    with open(path, "rb") as fh:
        if fh.read() != expected: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    expected = emit(path)
    confirm(path, expected)
if __name__ == "__main__":
    main()
