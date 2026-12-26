"""Check saved AI outputs against the rules in cases.json. No API key needed.

Save each answer as outputs/<case id>__<version>.txt, then run:
    python run_tests.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent


def has(term, text):
    """Whole-word match, ignoring case."""
    return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.IGNORECASE) is not None


def check(case, text):
    """Return a list of failed rules (empty means pass)."""
    fails = [f"missing '{t}'" for t in case.get("must_include", []) if not has(t, text)]
    fails += [f"contains '{t}'" for t in case.get("must_not_include", []) if has(t, text)]
    limit = case.get("max_words")
    if limit and len(text.split()) > limit:
        fails.append(f"over {limit} words")
    if case.get("is_json"):
        try:
            json.loads(text)
        except ValueError:
            fails.append("not valid JSON")
    return fails


def main():
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    totals = {}
    for case in cases:
        files = sorted((HERE / "outputs").glob(f"{case['id']}__*.txt"))
        if not files:
            print(f"SKIP  {case['id']} (no saved output)")
        for path in files:
            version = path.stem.split("__")[-1]
            fails = check(case, path.read_text(encoding="utf-8-sig").strip())
            passed, run = totals.get(version, (0, 0))
            totals[version] = (passed + (not fails), run + 1)
            print(f"{'FAIL' if fails else 'PASS'}  {case['id']} [{version}] {', '.join(fails)}")
    for version, (passed, run) in sorted(totals.items()):
        print(f"{version}: {passed}/{run} passed")


if __name__ == "__main__":
    main()
