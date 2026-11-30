"""Cerbi metrics, October 2026.

Every number in docs/cerbi/*.md comes from this file. All of them are
MEASURED: aggregates read off Cerbi's own analytics report for documents
received 1-31 October 2026 (run 2026-11-10 21:05 UTC). The raw report names
internal systems and carries BOL and load numbers, so it is not in this
repo. Money is left out on purpose: no costs, invoice amounts or wages.

Counts are published rounded, using round_count() below: to the nearest 100
from 1,000, to the nearest 10 from 100, exact under 100. Percentages are
copied from the report, so they come from the exact counts, not the rounded
ones. When refreshing, round each count with round_count() before pasting
it here; never paste the exact count.

    python docs/cerbi/metrics.py      # rewrites metrics.json

No dependencies beyond the standard library.
"""

import json
from pathlib import Path

AS_OF = "October 2026"
REPORT_RUN = "2026-11-10 21:05 UTC"


def round_count(n):
    """Round a count for publishing (half up, not banker's rounding)."""
    step = 100 if n >= 1_000 else 10 if n >= 100 else 1
    return (n + step // 2) // step * step


# ------------------------------------------------------------ volume
DOCUMENTS = 9_100
PER_WEEKDAY, PER_WEEKEND_DAY = 380, 81
SOURCES = {                    # how documents came in: (count, % of documents)
    "Fleet telematics": (3_700, 40.7),
    "Saved email files": (3_000, 32.8),
    "Shared mailbox": (2_300, 25.7),
    "Uploads": (81, 0.9),
}
DOCS_FAILED = 5

# ------------------------------------------------------------ loads: (count, % of loads)
LOADS = 13_700
FILED = (13_300, 96.5)
FILED_NEVER_HELD = (7_100, 51.9)   # filed without ever being held
FILED_AFTER_HOLD = (6_100, 44.6)   # filed after a hold or a person's action
NOT_FILED = {"limbo": (210, 1.5), "rejected": (140, 1.0), "purgatory": (130, 1.0)}

# ------------------------------------------------------------ holds: (count, % of holds)
HOLDS = 10_700
HOLD_OUTCOMES = {
    "Cleared by Cerbi": (4_600, 43.1),
    "Replaced by a re-read": (4_600, 42.8),
    "Cleared by a person": (1_100, 10.5),
    "Still open": (350, 3.2),
    "Discarded": (55, 0.5),
}
BIGGEST_HOLD = {"name": "No matching load in the ERP after a re-read",
                "holds": 3_100, "median_h": 47.1, "p90_h": 160.6, "cleared_by_cerbi": 2_400}

# ------------------------------------------------------------ speed
EMAIL_TO_DECISION_H = {"median": 21, "p90": 179}
PURGATORY_MEDIAN_H = 47.5

# ------------------------------------------------------------ quality
CORRECTED_PCT = 2.0            # filed loads a person changed: a lower bound on errors
FIELD_EDITS = {"BOL number": 220, "load number": 140, "carrier": 93, "order number": 13, "delivery date": 6}

# ------------------------------------------------------------ freight audit (counts only)
AUDIT = {"Duplicate invoices closed, not paid twice": 61,
         "BOL on another invoice, sent to a person to confirm": 37,
         "Resent with changes, waiting on which copy is owed": 76}

# ------------------------------------------------------------ read paths (no amounts)
READ_PATHS = [  # (path, % of reads, % of model spend); a re-read counts as a read
    ("Read one at a time", 31.1, 37),
    ("Batch read", 31.7, 27),
    ("Grouped packet, batch", 1.1, 19),
    ("Grouped packet", 0.8, 17),
    ("Telematics (already typed)", 35.3, 0),
]


def entry(pair):
    n, p = pair
    return {"n": n, "pct": p}


def check():
    """The published counts must already be rounded, and every share must
    agree with its rounded counts to within a point."""
    counts = [DOCUMENTS, LOADS, HOLDS, *(n for n, _ in SOURCES.values()),
              FILED[0], FILED_NEVER_HELD[0], FILED_AFTER_HOLD[0],
              *(n for n, _ in NOT_FILED.values()), *(n for n, _ in HOLD_OUTCOMES.values())]
    for n in counts:
        assert n == round_count(n), f"{n} is not rounded"
    for total, parts in ((DOCUMENTS, SOURCES.values()),
                         (LOADS, [FILED, FILED_NEVER_HELD, FILED_AFTER_HOLD, *NOT_FILED.values()]),
                         (HOLDS, HOLD_OUTCOMES.values())):
        for n, p in parts:
            assert abs(100 * n / total - p) < 1, f"{n}/{total} vs {p}%"
    assert abs(sum(p for _, p, _ in READ_PATHS) - 100) < 0.5


def build():
    check()
    m = {
        "as_of": AS_OF,
        "report_run": REPORT_RUN,
        "rounding": "counts to the nearest 100 from 1,000 and 10 from 100; percentages from exact counts",
        "documents": DOCUMENTS,
        "sources": {k: entry(v) for k, v in SOURCES.items()},
        "outcome": {
            "loads": LOADS,
            "filed": FILED[0], "filed_pct": FILED[1],
            "filed_never_held": FILED_NEVER_HELD[0], "filed_never_held_pct": FILED_NEVER_HELD[1],
            "filed_after_hold": FILED_AFTER_HOLD[0], "filed_after_hold_pct": FILED_AFTER_HOLD[1],
            **{k: n for k, (n, _) in NOT_FILED.items()},
            **{f"{k}_pct": p for k, (_, p) in NOT_FILED.items()},
        },
        "holds": {"total": HOLDS,
                  "outcomes": {k: entry(v) for k, v in HOLD_OUTCOMES.items()},
                  "biggest": BIGGEST_HOLD},
        "speed": {"email_to_decision_h": EMAIL_TO_DECISION_H, "purgatory_median_h": PURGATORY_MEDIAN_H},
        "quality": {"corrected_pct": CORRECTED_PCT, "field_edits": FIELD_EDITS, "docs_failed": DOCS_FAILED},
        "audit": AUDIT,
        "read_paths": [{"path": p, "reads_pct": r, "spend_pct": s} for p, r, s in READ_PATHS],
    }
    out = Path(__file__).with_name("metrics.json")
    out.write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    build()
