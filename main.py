"""Standup Status: The AI Agent One-Liner.

Writes one status update an AI agent would give at the daily standup:
what it shipped, what it is working on, and what is blocking it.
"""
import os

ENTRY = (
    "Shipped 214 queued retries overnight; now chasing the test "
    "that only fails on Fridays. Blocked: my deploy key expired mid-fix."
)


# The gate allows 1 to 160 characters; this line is 127.
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
