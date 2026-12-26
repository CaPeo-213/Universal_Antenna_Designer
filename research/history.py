"""Reading history per workspace. Only file references and positions are stored."""

import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


class History:
    def __init__(self, root):
        self.path = Path(root) / ".uad" / "reading-history.json"
        self.items = []
        self.warning = ""
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                raise ValueError("Invalid reading history")
            self.items = [
                r
                for r in data
                if isinstance(r, dict)
                and isinstance(r.get("path"), str)
                and type(r.get("page")) == int
                and type(r.get("pages")) == int
                and 1 <= r["page"] <= r["pages"]
            ][:20]
        except FileNotFoundError:
            pass
        except (ValueError, OSError) as exc:
            self.warning = str(exc)

    def position(self, path):
        return next((r["page"] for r in self.items if Path(r["path"]) == path), 1)

    def save(self):
        tmp = None
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(
                "w", dir=self.path.parent, encoding="utf-8", delete=False
            ) as stream:
                tmp = Path(stream.name)
                json.dump(self.items, stream, ensure_ascii=False)
            os.replace(tmp, self.path)
            self.warning = ""
        except OSError as exc:
            self.warning = str(exc)
            if tmp:
                try:
                    tmp.unlink(missing_ok=True)
                except OSError:
                    pass

    def remember(self, path, page, pages):
        self.items = [dict(path=str(path), page=page, pages=pages)] + [
            r for r in self.items if Path(r["path"]) != path
        ][:19]
        self.save()

    def clear(self):
        self.items = []
        self.save()
