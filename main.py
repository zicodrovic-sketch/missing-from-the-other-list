"""One Spreadsheet Formula That Saves an Hour — entry program.

The guide below teaches a single Google Sheets formula that reconciles
two lists: it spills every value present in column A but absent from
column B, sorted and deduped, so nobody has to drag a helper lookup
column down thousands of rows and then filter the leftovers by hand.
Running this file writes that guide, unchanged, to /output/entry.txt.
"""

import os

# The entry text is kept as one plain block so what a reader sees in
# this repository is byte-for-byte what the judge receives.
ENTRY = """Find Who's Missing From the Other List (Google Sheets)

Paste in C2:
=IFERROR(SORT(UNIQUE(FILTER(A2:A,A2:A<>"",ISNA(MATCH(A2:A,B2:B,0))))),"All matched")

When to use: comparing two long lists — registrations vs check-ins, system stock vs counted stock, orders vs shipments. It replaces a helper MATCH/VLOOKUP column dragged down thousands of rows, then filtering, deduping and sorting. Paste once: it spills the sorted, deduped values in A missing from B, updating itself.

Example:
A Registered | B Checked in | Result
Ana | Ben | Ana
Ben | Dan | Cleo
Cleo | |
Dan | |
Ana | |

Error checklist:
- "All matched" = nothing missing, not an error.
- A value known to be in B still shows: trailing spaces — TRIM both lists.
- IDs won't match: text in one list, numbers in the other; format both alike.
- Header in results: start both ranges at row 2, as written.
- #REF!: clear cells below C2 so the result can spill.
Swap A and B for the reverse gaps."""


MAX_CHARS = 1000


def main():
    # The gate accepts 1-1000 UTF-8 characters of non-blank text.
    # Fail loudly here rather than emit an entry the gate would void.
    # (The IFERROR wrapper in the formula itself exists for the same
    # reason: an empty mismatch should read "All matched", not #N/A.)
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
