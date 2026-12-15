import os

ENTRY = """CLEAN LIST IN ONE CELL (Google Sheets / Excel 365)
Paste in C2 only; the answer spills down by itself:
=LET(t,MAP(A2:A10000,LAMBDA(x,IF(x="","",TRIM(x)))),SORT(UNIQUE(FILTER(t,t<>""))))
When to use: a pasted roster/order/guest list has blanks, stray spaces and repeats. One cell replaces deleting blanks, trimming, deduping and sorting hundreds of rows by hand — no helper column, no drag-down — and refreshes itself when A changes.
Example: A2:A7 = " Ani ", Budi, Ani, (blank), Citra, Budi
Result from C2: Ani, Budi, Citra (each once, trimmed, A-Z)
Error checklist:
- #REF! / #SPILL!: something sits below C2. Clear C3:C; only C2 holds the formula.
- Header sneaks in: start at A2, not A1. List past row 10000? Raise the 10000.
- Numbers or dates turn to text (TRIM does that): use this for names/labels; keep numeric columns separate.
- Semicolon locale: swap the commas for ; between arguments.
- Want first-seen order instead of A-Z: drop the SORT( ) wrapper.
"""

# Reviser pass: also fail loudly if the spill formula itself ever goes missing.
assert "SORT(UNIQUE(FILTER(" in ENTRY
# Guard the gate locally: cap, and all four required parts present.
assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
for part in ("=LET(", "When to use:", "Example:", "Error checklist:"):
    assert part in ENTRY, part

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
