"""Run the PDF pipeline in fresh subprocesses. Write results to a new directory."""

import argparse, csv, json, sys, subprocess
from pathlib import Path

FIELDS = "id file pages table_values caption_text number_labels figures_with_links scaled_views variants review status".split()


def safe_name(name):
    return "'" + name if name.lstrip().startswith(("=", "-", "+", "@")) else name


def summarize(d):
    figs = d["dimensions"]["figures"]
    rows = d["dimensions"]["tables"]
    linked = sum(bool(g.get("auto_links")) for g in figs)
    scales = sum(bool(g["parts"] and g["px_per_mm"]) for g in figs)
    return dict(
        pages=len(d["pages"]),
        table_values=sum(v["source"] in ("PDF", "OCR", "Cell", "Pair") for v in rows),
        caption_text=sum(v["source"] in ("Caption", "Text") for v in rows),
        number_labels=sum(v["kind"] == "number" for v in d["math_ocr"]["items"]),
        figures_with_links=linked,
        scaled_views=scales,
        variants=sum("variant" in g for g in figs),
        review=sum(
            v["status"] != "Khớp" for g in figs for v in g.get("auto_links", [])
        ),
        status="CHECK_GEOMETRY" if scales else "NO_SCALE",
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--timeout", type=int, default=900)
    a = parser.parse_args()
    if not a.folder.is_dir() or a.timeout < 1:
        parser.error("Check source directory and timeout")
    files = sorted(
        p.resolve()
        for p in a.folder.rglob("*")
        if p.is_file() and p.suffix.lower() == ".pdf"
    )
    if not files:
        parser.error("No PDF files")
    a.output.mkdir(parents=True, exist_ok=False)
    errors = 0
    with (a.output / "summary.csv").open(
        "w", encoding="utf-8-sig", newline=""
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        for i, p in enumerate(files, 1):
            target = a.output / f"{i:03}"
            print(i, p.name, flush=True)
            try:
                with (a.output / f"{i:03}.log").open("w") as log:
                    subprocess.run(
                        [
                            sys.executable,
                            "-m",
                            "research.extract",
                            str(p),
                            str(target.resolve()),
                        ],
                        cwd=Path(__file__).resolve().parents[1],
                        stdout=log,
                        stderr=log,
                        check=True,
                        timeout=a.timeout,
                    )
                row = summarize(
                    json.loads((target / "extraction.json").read_text(encoding="utf8"))
                )
            except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
                row = dict(status=type(exc).__name__)
                errors += 1
            name = str(p.relative_to(a.folder.resolve()))
            writer.writerow(dict(row, id=i, file=safe_name(name)))
            stream.flush()
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
