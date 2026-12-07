import argparse, csv, json
from pathlib import Path

def clean(source, destination, report, encoding="utf-8-sig"):
    source, destination, report = map(Path, (source, destination, report))
    if len({p.resolve() for p in (source,destination,report)}) != 3:
        raise ValueError("Input, output and report must use different paths")
    if destination.exists() or report.exists():
        raise ValueError("Output/report already exists; choose fresh paths")
    with source.open(newline="", encoding=encoding) as f:
        rows = list(csv.reader(f, strict=True))
    if not rows:
        raise ValueError("Input is empty")
    header = [c.strip() for c in rows[0]]
    if not all(header) or len(set(header)) != len(header):
        raise ValueError("Headers must be nonempty and unique after trimming")
    seen, result = set(), []
    stats = dict(input_rows=len(rows)-1, output_rows=0, blank_rows=0, duplicate_rows=0)
    for n, row in enumerate(rows[1:], 2):
        row = [c.strip() for c in row]
        if not any(row):
            stats["blank_rows"] += 1
            continue
        if len(row) != len(header):
            raise ValueError(f"Row {n}: expected {len(header)} columns, got {len(row)}")
        key = tuple(row)
        if key in seen:
            stats["duplicate_rows"] += 1
            continue
        seen.add(key)
        result.append(row)
    stats["output_rows"] = len(result)
    with destination.open("x", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(result)
    with report.open("x", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)
    return stats

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Offline CSV cleanup; original file stays intact")
    p.add_argument("input")
    p.add_argument("output")
    p.add_argument("--report", default="cleanup-report.json")
    p.add_argument("--encoding", default="utf-8-sig")
    a = p.parse_args()
    try:
        print(json.dumps(clean(a.input,a.output,a.report,a.encoding), ensure_ascii=False))
    except (ValueError, OSError, UnicodeError, csv.Error) as e:
        p.exit(1, f"Error: {e}\n")
