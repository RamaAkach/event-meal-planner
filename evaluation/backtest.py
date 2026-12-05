"""
Leave-one-out backtest of the Event Meal Planner forecast.

For each past event: hide it, compute the food rate from the other events
(same event type if there are at least 2, otherwise all events), plan the
order (reservations x food rate x (1 + buffer), rounded up, never more than
one per reservation), and compare leftovers with today's rule of ordering
one meal per reservation.

This mirrors the logic in prototype/index.html ("Accuracy on past events").

Run:  python3 evaluation/backtest.py            (default 20% buffer)
      python3 evaluation/backtest.py --buffers  (compare 0%-30%)
"""
import csv, math, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "sample-events.csv")


def load(path=DATA):
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            rows.append({
                "name": r["name"], "type": r["type"],
                "rsvps": int(r["rsvps"]), "ordered": int(r["servings_ordered"]),
                "left": float(r["servings_left_over"]),
                "ran_out": r["ran_out"].strip().lower() in ("yes", "y", "true", "1"),
                "cost": float(r["cost_per_serving"] or 18),
            })
    return rows


def eaten(e):
    return max(0.0, e["ordered"] - e["left"])


def food_rate(event_type, events):
    """Total eaten / total reservations for that type (all events if fewer than 2 of the type)."""
    same = [e for e in events if e["type"].lower() == event_type.lower()]
    use = same if len(same) >= 2 else events
    return sum(eaten(e) for e in use) / sum(e["rsvps"] for e in use)


def plan(rsvps, rate, buffer_pct):
    return min(rsvps, math.ceil(rsvps * rate * (1 + buffer_pct / 100) - 1e-9))


def backtest(events, buffer_pct=20):
    rows, w_new, w_old, short = [], 0.0, 0.0, 0
    for e in events:
        others = [x for x in events if x is not e]
        order = plan(e["rsvps"], food_rate(e["type"], others), buffer_pct)
        ate = eaten(e)
        left_new, left_old = max(0.0, order - ate), max(0.0, e["rsvps"] - ate)
        is_short = ate > order or (e["ran_out"] and order <= ate)
        w_new += left_new; w_old += left_old; short += is_short
        rows.append([e["name"], e["type"], e["rsvps"], round(ate, 1), order, round(left_new, 1), round(left_old, 1), "yes" if is_short else "no"])
    cost = events[0]["cost"]
    return rows, round(w_new), round(w_old), short, cost


if __name__ == "__main__":
    events = load()
    if "--buffers" in sys.argv:
        print(f"{'Buffer':>7} {'Leftovers':>10} {'Old rule':>9} {'Less waste':>11} {'Short':>6}")
        for b in (0, 10, 15, 20, 25, 30):
            _, wn, wo, sh, _ = backtest(events, b)
            print(f"{b:>6}% {wn:>10} {wo:>9} {round((wo - wn) / wo * 100):>10}% {sh:>6}")
        sys.exit()
    rows, wn, wo, sh, cost = backtest(events)
    out = os.path.join(HERE, "results.csv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["event", "type", "reservations", "eaten", "planner_order", "left_over_planner", "left_over_one_per_reservation", "ran_short"])
        w.writerows(rows)
    print(f"Events tested:            {len(rows)}")
    print(f"Leftover servings:        {wn} (planner) vs {wo} (one per reservation)")
    print(f"Less waste:               {round((wo - wn) / wo * 100)}%")
    print(f"Money saved:              ${(wo - wn) * cost:,.0f} at ${cost:.0f} per serving")
    print(f"Events where food ran short: {sh}")
    print(f"Per-event results written to {os.path.relpath(out)}")
