"""Local, reference-only bibliography. One short SQLite transaction per operation."""

import hashlib
import re
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

from .recognition import RULES, fold, recognize

EDITABLE = (
    "title",
    "authors",
    "year",
    "doi",
    "family",
    "collection",
    "tags",
    "notes",
    "cst",
    "favorite",
)
DOI = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)


def classify(text):
    return recognize([dict(page=1, text=text[:4000])])["family"]


def extract_doi(text):
    text = re.split(
        r"(?im)^\s*(?:references|bibliography|tài liệu tham khảo)\s*$", text, 1
    )[0]
    candidates = DOI.findall(text)
    if not candidates:
        return ""
    value = candidates[0].rstrip(".,;:")
    while value.endswith(")") and value.count(")") > value.count("("):
        value = value[:-1]
    return value.lower() if len(value) > 8 and value.split("/", 1)[1] else ""


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            sha.update(block)
    return sha.hexdigest()


def metadata(path):
    from .reader import load_document

    doc = load_document(path)
    try:
        fields = doc.MetaDataField

        def field(k):
            return str(doc.metaData(k) or "").strip()

        title = field(fields.Title)
        if title.casefold() in ("untitled", "anonymous", "none"):
            title = ""
        author = field(fields.Author)
        if author.casefold() in ("anonymous", "unknown"):
            author = ""
        first = doc.getAllText(0).text()[:16000]
        subject = field(fields.Subject) + " " + field(fields.Keywords)
        doi = extract_doi(subject) or extract_doi(first)
        family = recognize([dict(page=1, text=first + "\n\n" + subject)], title)["family"]
        return dict(
            title=title or path.stem,
            authors=author,
            doi=doi,
            family=family,
            pages=doc.pageCount(),
        )
    finally:
        doc.close()


def matches(r, query):
    text = fold(" ".join(str(r[k]) for k in EDITABLE[:-1] + ("path",)))
    return all(word in text for word in fold(query).split())


class PaperStore:
    def __init__(self, root):
        self.path = Path(root).resolve() / ".uad" / "papers.sqlite3"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            if db.execute("PRAGMA user_version").fetchone()[0] not in (0, 1):
                raise ValueError("Unsupported Paper Library database version")
            db.execute("""CREATE TABLE IF NOT EXISTS papers (
                id INTEGER PRIMARY KEY AUTOINCREMENT, path TEXT UNIQUE NOT NULL, digest TEXT UNIQUE NOT NULL,
                pages INTEGER NOT NULL, title TEXT NOT NULL, authors TEXT NOT NULL, year TEXT NOT NULL DEFAULT '',
                doi TEXT NOT NULL DEFAULT '',family TEXT NOT NULL,collection TEXT NOT NULL DEFAULT '',
                tags TEXT NOT NULL DEFAULT '', notes TEXT NOT NULL DEFAULT '', favorite INTEGER NOT NULL DEFAULT 0,
                cst TEXT NOT NULL DEFAULT '', added TEXT DEFAULT CURRENT_TIMESTAMP,revision INTEGER NOT NULL DEFAULT 0)""")
            db.execute("CREATE INDEX IF NOT EXISTS paper_doi ON papers(doi)")
            db.execute("PRAGMA user_version=1")

    @contextmanager
    def connect(self):
        with closing(sqlite3.connect(str(self.path), timeout=3)) as db:
            db.row_factory = sqlite3.Row
            with db:
                yield db

    def all(self):
        with self.connect() as db:
            return [
                dict(r)
                for r in db.execute(
                    "SELECT * FROM papers ORDER BY favorite DESC,id DESC"
                )
            ]

    def get(self, pk):
        with self.connect() as db:
            r = db.execute("SELECT * FROM papers WHERE id=?", (pk,)).fetchone()
        if r is None:
            raise ValueError("Paper no longer in the library. Refresh the list.")
        return dict(r)

    def add(self, file):
        p = Path(file).resolve(strict=True)
        if not p.is_file() or p.suffix.lower() != ".pdf":
            raise ValueError("Select a PDF file")
        stamp = p.stat()
        fingerprint = digest(p)
        with self.connect() as db:
            r = db.execute(
                "SELECT id FROM papers WHERE digest=?", (fingerprint,)
            ).fetchone()
            if r:
                return "Duplicate", r["id"]
            if db.execute("SELECT id FROM papers WHERE path=?", (str(p),)).fetchone():
                raise ValueError(
                    "File changed at this path. Review the existing record before replacing it."
                )
        info = metadata(p)
        after = p.stat()
        if (stamp.st_size, stamp.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise ValueError("File changed during import")
        with self.connect() as db:
            same = (
                info["doi"]
                and db.execute(
                    "SELECT id FROM papers WHERE doi=?", (info["doi"],)
                ).fetchone()
            )
            cur = db.execute(
                "INSERT INTO papers(path,digest,pages,title,authors,doi,family) VALUES(:path,:digest,:pages,:title,:authors,:doi,:family)",
                dict(info, path=str(p), digest=fingerprint),
            )
            return ("Added • same DOI" if same else "Added"), cur.lastrowid

    def edit(self, row, **values):
        if not values or set(values) - set(EDITABLE):
            raise ValueError("Invalid paper fields")
        for k, v in values.items():
            if k == "favorite":
                if v not in (True, False):
                    raise ValueError("Invalid favorite")
                values[k] = int(v)
            elif not isinstance(v, str):
                raise ValueError("Expected text")
            else:
                values[k] = v.strip()
        if not values.get("title", "ok"):
            raise ValueError("Title is required")
        if values.get("year") and not re.fullmatch(r"[12]\d{3}", values["year"]):
            raise ValueError("Use a four-digit publication year or leave blank")
        if values.get("doi"):
            v = re.sub(
                r"(?i)^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", values["doi"]
            )
            if not DOI.fullmatch(v):
                raise ValueError("Use a DOI such as 10.1234/example or leave blank")
            values["doi"] = v.lower()
        if values.get("cst") and values["cst"] != row["cst"]:
            p = Path(values["cst"]).resolve()
            if not p.is_file() or p.suffix.lower() != ".cst":
                raise ValueError("Choose an existing .cst project")
            values["cst"] = str(p)
        self._update(row, values)

    def _update(self, row, values):
        with self.connect() as db:
            fields = ",".join(k + "=?" for k in values)
            cur = db.execute(
                f"UPDATE papers SET {fields},revision=revision+1 WHERE id=? AND revision=?",
                (*values.values(), row["id"], row["revision"]),
            )
            if not cur.rowcount:
                raise ValueError(
                    "Paper changed elsewhere. Refresh before editing again."
                )

    def relink(self, row, path):
        p = Path(path).resolve(strict=True)
        if p.suffix.lower() != ".pdf" or digest(p) != row["digest"]:
            raise ValueError("Select the identical PDF at its new location")
        self._update(row, {"path": str(p)})

    def remove(self, row):
        with self.connect() as db:
            if not db.execute(
                "DELETE FROM papers WHERE id=? AND revision=?",
                (row["id"], row["revision"]),
            ).rowcount:
                raise ValueError("Refresh the library first")

    def backup(self, destination):
        dest = Path(destination)
        with dest.open("xb"):
            pass
        try:
            with self.connect() as db, closing(sqlite3.connect(str(dest))) as other:
                db.backup(other)
        except Exception:
            dest.unlink(missing_ok=True)
            raise
