#!/usr/bin/env python3
"""Your closet as a list. Commands: add, list, change, remove, gaps."""
import argparse
import json
import sys
from pathlib import Path

ME = Path(__file__).resolve().parents[1] / "me"
# closet field -> field in key-pieces.json
TRAITS = {"color": "colors", "fit": "fit", "material": "material"}


def read(path):
    if not path.exists():
        return []
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        sys.exit(f"{path} is not valid JSON (line {error.lineno}): {error.msg}. Fix that line and try again.")
    if not isinstance(items, list) or not all(isinstance(i, dict) and i.get("name") and i.get("type") for i in items):
        sys.exit(f"{path} must be a list in which every piece has a name and a type.")
    return items


def write(path, items):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def low(value):
    return str(value or "").strip().lower()


def compare(piece, item):
    """(wrong, unknown): traits that do not match, and traits the closet does not state."""
    wrong, unknown = [], []
    for field, key in TRAITS.items():
        wanted = [low(v) for v in piece.get(key) or []]
        if not wanted:
            continue
        if not low(item.get(field)):
            unknown.append(field)
        elif low(item[field]) not in wanted:
            wrong.append(field)
    return wrong, unknown


def find_gaps(pieces, closet):
    """Key pieces the closet lacks. Each owned item counts for one key piece at most."""
    owned = [i for i in closet if not i.get("wish")]
    options = []
    for piece in pieces:
        types = [low(t) for t in piece["type"]]
        options.append([n for n, i in enumerate(owned) if low(i["type"]) in types and compare(piece, i) == ([], [])])
    slots = [p for p, piece in enumerate(pieces) for _ in range(piece.get("count") or 1)]
    taken = {}

    def place(slot, seen):
        for n in options[slots[slot]]:
            if n not in seen:
                seen.add(n)
                if n not in taken or place(taken[n], seen):
                    taken[n] = slot
                    return True
        return False

    for slot in range(len(slots)):
        place(slot, set())
    filled = [slots[s] for s in taken.values()]
    gaps = []
    for p, piece in enumerate(pieces):
        short = (piece.get("count") or 1) - filled.count(p)
        if short <= 0:
            continue
        types, close = [low(t) for t in piece["type"]], []
        for n, item in enumerate(owned):
            if low(item["type"]) not in types or n in taken:
                continue
            wrong, unknown = compare(piece, item)
            if len(wrong) <= 1:
                note = [f"different {f}" for f in wrong] + [f"{f} not filled in" for f in unknown]
                close.append(f"{item['name']} ({', '.join(note)})")
        gaps.append({**piece, "short": short, "close": close})
    return gaps


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dir", type=Path, default=ME, help="folder with closet.json (default: me)")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for cmd in ("add", "change"):
        p = sub.add_parser(cmd)
        if cmd == "change":
            p.add_argument("id", type=int)
        for field in ("name", "type"):
            p.add_argument(f"--{field}", required=cmd == "add")
        for field in ("color", "fit", "material", "brand", "size", "notes"):
            p.add_argument(f"--{field}")
        p.add_argument("--wish", action=argparse.BooleanOptionalAction, default=None, help="wanted, not owned")
    sub.add_parser("list")
    sub.add_parser("gaps")
    sub.add_parser("remove").add_argument("id", type=int)
    args = parser.parse_args(argv)

    path = args.dir / "closet.json"
    closet = read(path)
    given = {k: v for k, v in vars(args).items() if k not in ("cmd", "dir", "id") and v is not None}
    if args.cmd in ("change", "remove"):
        item = next((i for i in closet if i["id"] == args.id), None)
        if not item:
            sys.exit(f"No piece with number {args.id}.")
    if args.cmd == "add":
        item = {"id": max((i["id"] for i in closet), default=0) + 1, **given}
        write(path, closet + [item])
        print(f"Added {item['id']}: {item['name']}")
    elif args.cmd == "change":
        item.update(given)
        write(path, closet)
        print(f"Changed {item['id']}: {item['name']}")
    elif args.cmd == "remove":
        write(path, [i for i in closet if i is not item])
        print(f"Removed {item['id']}: {item['name']}")
    elif args.cmd == "list":
        for i in sorted(closet, key=lambda i: (low(i["type"]), i["id"])):
            extra = " · ".join(str(i[k]) for k in ("color", "fit", "material", "brand", "size", "notes") if i.get(k))
            print(f"{i['id']:>3}  {i['type']:<12} {i['name']}{'  [WISH]' if i.get('wish') else ''}{'  ' + extra if extra else ''}")
        print(f"{sum(not i.get('wish') for i in closet)} pieces owned")
    else:
        pieces = read(args.dir / "key-pieces.json")
        if not pieces:
            sys.exit("No key-pieces.json yet. Run /style-interview first.")
        gaps = find_gaps(pieces, closet)
        for g in gaps:
            price = f" · max {g['max_price']}" if g.get("max_price") else ""
            print(f"- {g['name']} · need {g['short']}{price}" + (f"\n    close: {'; '.join(g['close'])}" if g["close"] else ""))
        known = {low(t) for p in pieces for t in p["type"]}
        other = [f"{i['id']} {i['name']} ({i['type']})" for i in closet if not i.get("wish") and low(i["type"]) not in known]
        if other:
            print(f"Not compared, no key piece has this type: {'; '.join(other)}")
        print(f"{len(gaps)} of {len(pieces)} key pieces missing")


if __name__ == "__main__":
    main()
