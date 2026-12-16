"""One Spreadsheet Formula That Saves an Hour — entry program.

The guide below teaches a single Google Sheets formula that catches
duplicate payments by fingerprint — same supplier, same amount, same
day — so a payment sent twice still surfaces even when its invoice
number was retyped and invoice-number checks pass. It spills every
suspect row at once instead of making anyone sort three columns and
scan thousands of rows by eye.
Running this file writes that guide, unchanged, to /output/entry.txt.
"""

import os

# The entry text is kept as one plain block so what a reader sees in
# this repository is byte-for-byte what the judge receives.
ENTRY = """Flag Duplicate Payments Even With a Mistyped Invoice Number (Google Sheets)

Paste in D2 (A Supplier, B Amount, C Date):
=IFERROR(FILTER(A2:C,A2:A<>"",B2:B<>"",C2:C<>"",COUNTIFS(A2:A,A2:A,B2:B,B2:B,C2:C,C2:C)>1),"No duplicate payments")

When to use: a payment goes out twice but the invoice number was retyped, so invoice checks pass. Same supplier + amount + day is the fingerprint. Paste once: it spills every row sharing it, instead of sorting and scanning thousands of rows.

Example:
Supplier | Amount | Date | Result
Acme | 400 | 3 May | Acme | 400 | 3 May
Beta | 150 | 3 May | Acme | 400 | 3 May
Acme | 400 | 3 May |
Acme | 400 | 4 May |

Error checklist:
- "No duplicate payments" = clean, not an error.
- Two genuine same-day orders at one price flag too; verify before reversing.
- Dates carrying times will not match; strip them to plain dates.
- Mixed formats miss matches: amounts numeric, supplier spelling consistent.
- #REF!: clear cells below/right of D2 so the result can spill."""


MAX_CHARS = 1000


def main():
    # The gate accepts 1-1000 UTF-8 characters of non-blank text.
    # Fail loudly here rather than emit an entry the gate would void.
    # (The IFERROR wrapper in the formula itself exists for the same
    # reason: a clean payment run should read "No duplicate payments",
    # not the #N/A an empty FILTER would otherwise spill.)
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
