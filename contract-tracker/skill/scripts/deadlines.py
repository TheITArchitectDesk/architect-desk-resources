"""Work out the last day to cancel for each contract and print the answer for the chat.

Usage: python3 deadlines.py contracts.json
       python3 deadlines.py contracts.json --days 90      (only what needs attention within 90 days)
The fields of contracts.json are described in SKILL.md. No extra packages needed.
"""
import calendar
import datetime as dt
import json
import sys

# --- change these if you like ---
RED_DAYS = 30
YELLOW_DAYS = 90
# --------------------------------

ICON = {"RED": "🔴", "YELLOW": "🟡", "GREEN": "🟢", "MISSED": "⚫", "ENDS": "🔵", "CHECK": "⚪"}


def nice(d):
    return f"{d.day} {d:%b %Y}"


def date(s):
    return dt.date.fromisoformat(s) if s else None


def add_months(d, n):
    m = d.month - 1 + n
    y, m = d.year + m // 12, m % 12 + 1
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def end_after(first_end, months, k):
    """End of the k-th renewal. A term that ends on the last day of a month keeps doing so."""
    d = add_months(first_end, months * k)
    last = calendar.monthrange(d.year, d.month)[1]
    if first_end.day == calendar.monthrange(first_end.year, first_end.month)[1]:
        d = d.replace(day=last)
    return d


def notice_day(end, value, unit):
    if unit == "months":
        return add_months(end, -value)
    return end - dt.timedelta(days=value * {"days": 1, "weeks": 7}[unit])


def work_out(c, today):
    """Returns current end, last day to cancel, status, note."""
    check = list(c.get("check") or [])
    first, renew, months = date(c.get("end")), c.get("auto_renew"), c.get("renew_months")
    value, unit = c.get("notice_value"), c.get("notice_unit")
    if first is None:
        return None, None, "CHECK", check or ["End date missing"]
    if renew is None:
        return first, None, "CHECK", check or ["Contract doesn't say if it renews"]
    if renew is False:
        note = [] if first >= today else ["Contract has already ended"]
        return first, None, "CHECK" if check or note else "ENDS", check + note
    if not months:
        return first, None, "CHECK", check + ["Length of the renewal missing"]
    k = 0
    while end_after(first, months, k) < today:
        k += 1
    end = end_after(first, months, k)
    if k:
        check = check + [f"Already renewed {k}x, first term ended {nice(first)}"]
    if value is None or unit not in ("days", "weeks", "months"):
        return end, None, "CHECK", check + ["Notice period missing"]
    last = notice_day(end, value, unit)
    left = (last - today).days
    if left < 0:
        return end, last, "MISSED", check + [f"Deadline missed. The current term still runs until {nice(end)}. Then the contract renews until {nice(end_after(first, months, k + 1))}"]
    status = "RED" if left <= RED_DAYS else "YELLOW" if left <= YELLOW_DAYS else "GREEN"
    return end, last, status, check


def main(src, days=None):
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    today = date(data.get("as_of")) or dt.date.today()
    rows = [(c, *work_out(c, today)) for c in data["contracts"]]
    order = {"RED": 0, "YELLOW": 0, "GREEN": 0, "MISSED": 1, "CHECK": 2, "ENDS": 3}
    rows.sort(key=lambda r: (order[r[3]], r[2] or r[1] or dt.date.max))
    if days is not None:   # keep near deadlines, missed ones and open points
        rows = [r for r in rows if r[3] in ("MISSED", "CHECK") or (r[2] and (r[2] - today).days <= days)]
    show = lambda d: f"{d.day} {d:%b %Y}" if d else "–"
    cell = lambda t: str(t or "–").replace("|", "/").replace("\n", " ")
    cost = lambda c: f"{c.get('currency') or ''} {c['annual_cost']:,.0f}".strip() + (" one-off" if c.get("one_off") else "") if c.get("annual_cost") is not None else "CHECK"

    read, expected = len(data.get("files_read") or []), data.get("files_expected")
    if expected and expected != read:
        print(f"**⚠️ Files: {expected} expected, but only {read} read. The list is not complete.**\n" if read < expected
              else f"**⚠️ Files: {expected} expected, but {read} read. Please check the number.**\n")
    else:
        print(f"**Files: {f'{expected} expected, ' if expected else ''}{read} read ✅** · As of {show(today)}\n")

    print("| | Contract | Last day to cancel | Days left | Cost per year | How to cancel | Source |")
    print("|---|---|---|---|---|---|---|")
    for c, end, last, status, note in rows:
        day = {"CHECK": "**CHECK**", "ENDS": f"Ends {show(end)}"}.get(status, f"**{show(last)}**")
        left = {"MISSED": "missed"}.get(status, (last - today).days if last else "–")
        how = "Not needed" if status == "ENDS" else cell(c.get("notice_form"))
        print(f"| {ICON[status]} | {cell(c.get('subject'))} ({cell(c.get('supplier'))}) | {day} | {left} | {cost(c)} | {how} | {cell(c.get('source'))} |")

    notes = [f"- **{cell(c.get('subject'))}:** {'; '.join(note)}" for c, _, _, _, note in rows if note]
    if notes:
        print("\n**Please look at these**\n" + "\n".join(notes))
    totals = {}
    for c, *_ in rows:
        if c.get("annual_cost") is not None and not c.get("one_off"):
            totals[c.get("currency") or "?"] = totals.get(c.get("currency") or "?", 0) + c["annual_cost"]
    missing = sum(c.get("annual_cost") is None for c, *_ in rows)
    if days is None:
        print("\n**Total per year:** " + " + ".join(f"{k} {v:,.0f}" for k, v in sorted(totals.items()))
              + (f" (cost missing for {missing})" if missing else "") + (" (without one-off costs)" if any(c.get("one_off") for c, *_ in rows) else ""))
    print(f"\n🔴 {RED_DAYS} days or less · 🟡 {YELLOW_DAYS} days or less · 🟢 more time · ⚫ missed · 🔵 ends by itself · ⚪ information missing")
    print("\nPlease check the dates against the contracts before you act.")


if __name__ == "__main__":
    args = sys.argv[1:]
    value = lambda name: args[args.index(name) + 1] if name in args else None
    main(args[0], int(value("--days")) if value("--days") else None)
