"""PDF equation evidence, restricted arithmetic, and patch transmission-line model.
Lengths in mm, frequencies in GHz, resistance in ohm.
"""

import ast
import math
import re
import unicodedata
from .paper_parameters import candidates

C = 299.792458
UNITS = {
    "fr": "GHz",
    "er": "",
    "h": "mm",
    "Z0": "Ω",
    "Rin": "Ω",
    "Redge": "Ω",
    "W": "mm",
    "L": "mm",
    "Wf": "mm",
    "spacing": "mm",
    "y0": "mm",
    "eeff": "",
    "dL": "mm",
}
N = r"(?:\d+(?:[.,]\d+)?|[.,]\d+)"
SYMBOL = r"(?:[WLRSDHlwdsrg][a-zA-Z_0-9]{0,9}|gap|pitch|spacing|lambda0|lambdag|y0|dL|eeff|fr|er|h|hsub|Z0)"
FORMS = {
    "W": "W = c/(2*fr)*sqrt(2/(er+1))",
    "L": "L = c/(2*fr*sqrt(eeff))-2*dL",
    "y0": "Rin(y0) = Redge*cos(pi*y0/L)^2",
}


def norm(s):
    s = (
        unicodedata.normalize("NFKC", s)
        .replace("−", "-")
        .replace("×", "*")
        .replace("·", "*")
        .replace("π", "pi")
        .replace("√", "sqrt")
    )
    s = re.sub(r"(?<=\d),(?=\d)", ".", s)
    for pat, key in [
        (r"ε_?(?:eff|reff)|epsilon_eff", "eeff"),
        (r"ε_?r|epsilon_r", "er"),
        (r"λ_?0", "lambda0"),
        (r"λ_?g", "lambdag"),
        (r"[Δ∆]L", "dL"),
        (r"\bf_?[r0]\b", "fr"),
        (r"\b[Ww]_?p\b", "W"),
        (r"\b[Ll]_?p\b", "L"),
        (r"\bW_f\b", "Wf"),
        (r"\bZ_0\b", "Z0"),
    ]:
        s = re.sub(pat, key, s)
    return s.strip()


def tree(expr):
    if len(expr) > 160:
        raise ValueError("Expression too long")
    expr = re.sub(r"(?<=\d)(?=[A-Za-z(])", "*", expr.replace("^", "**"))
    expr = re.sub(r"\)(?=[A-Za-z(])", ")*", expr)
    try:
        t = ast.parse(expr.strip(), mode="eval").body
    except (SyntaxError, ValueError, RecursionError):
        raise ValueError("Unsupported notation") from None
    nodes = list(ast.walk(t))
    if len(nodes) > 65:
        raise ValueError("Expression too complex")
    for n in nodes:
        if type(n) not in (
            ast.Name,
            ast.Load,
            ast.Constant,
            ast.BinOp,
            ast.Add,
            ast.Sub,
            ast.Mult,
            ast.Div,
            ast.Pow,
            ast.UnaryOp,
            ast.USub,
            ast.UAdd,
            ast.Call,
        ):
            raise ValueError("Unsupported expression")
        if isinstance(n, ast.Name) and not re.fullmatch(
            SYMBOL + r"|pi|c|sqrt|cos|sin|acos|log", n.id
        ):
            raise ValueError("Unsupported symbol")
        if isinstance(n, ast.Constant) and type(n.value) not in (float, int):
            raise ValueError("Invalid number")
        if isinstance(n, ast.Call) and (
            not isinstance(n.func, ast.Name)
            or n.func.id not in ("sqrt", "cos", "sin", "acos", "log")
            or len(n.args) != 1
            or n.keywords
        ):
            raise ValueError("Invalid function")
    return t


def evaluate(n, env):
    if isinstance(n, ast.Constant):
        x = float(n.value)
    elif isinstance(n, ast.Name):
        x = env[n.id]
    elif isinstance(n, ast.Call):
        x = getattr(math, n.func.id)(evaluate(n.args[0], env))
    elif isinstance(n, ast.UnaryOp):
        x = (-1 if isinstance(n.op, ast.USub) else 1) * evaluate(n.operand, env)
    else:
        a, b = evaluate(n.left, env), evaluate(n.right, env)
        if isinstance(n.op, ast.Add):
            x = a + b
        elif isinstance(n.op, ast.Sub):
            x = a - b
        elif isinstance(n.op, ast.Mult):
            x = a * b
        elif isinstance(n.op, ast.Div):
            x = a / b
        elif abs(b) <= 8:
            x = math.pow(a, b)
        else:
            raise ValueError("Exponent out of range")
    if not math.isfinite(x) or abs(x) > 1e14:
        raise ValueError("Out of range")
    return x


def read_rows(page, lines, out):
    """Retain intact lines plus nearby pixels for numbered, broken math fonts."""
    import pymupdf as pdf
    from .equation_ocr import tables

    # Re-read without PDF CID fallback so broken glyphs are explicit.
    raw = [
        dict(text="".join(v["text"] for v in l["spans"]).strip(), bbox=l["bbox"])
        for b in page.get_text("dict", flags=0)["blocks"]
        for l in b.get("lines", [])
    ]
    lines = [v for v in raw if v["text"]]
    rows = []
    seen = set()
    for line in lines:
        x, y, r, b = line["bbox"]
        s = line["text"]
        k = (round(x), round(y), s)
        if k in seen:
            continue
        seen.add(k)
        if len(rows) < 2600:
            rows.append(dict(text=s[:350], x=round(x), y=round(y)))
    rows.sort(key=lambda q: (q["x"], q["y"]))
    # Keep nearby statements in column order for wrapped prose.
    eq = []
    for row in rows:
        hit = re.search(r"\((\d{1,3})\)\s*$", row["text"])
        if not hit or len(eq) >= 20:
            continue
        x, y = row["x"], row["y"]
        nearby = [
            v
            for v in rows
            if abs(v["y"] - y) <= 10
            and x - 255 <= v["x"] <= x + 10
            and "=" in v["text"]
        ]
        if not nearby:
            continue
        left = min(v["x"] for v in nearby)
        if any(v["number"] == hit[1] and abs(v["y"] - y) < 8 for v in eq):
            continue
        clip = (
            pdf.Rect(
                left - 10,
                y - 17,
                min(
                    page.rect.width,
                    (
                        x + 21
                        if x - left > 135 and row["text"].strip().startswith("(")
                        else max(x + 85, left + 220)
                    ),
                ),
                y + 28,
            )
            & page.rect
        )
        if clip.is_empty:
            continue
        name = f"eq_{page.number+1:04d}_{len(eq)+1:02d}.png"
        try:
            page.get_pixmap(matrix=pdf.Matrix(3, 3), clip=clip, annots=False).save(
                str(out / name)
            )
        except (ValueError, RuntimeError):
            continue
        eq.append(
            dict(
                pdf_box=list(clip),
                number=hit[1],
                image=name,
                y=y,
                x=left,
                broken=any("�" in v["text"] for v in nearby),
            )
        )
    return dict(
        rows=rows,
        clips=sorted(eq, key=lambda a: a["number"]),
        tables=tables(page, lines, out),
    )


def extract(data):
    from .recognition import normalized

    pages = data["pages"]
    lead = normalized(pages[0]["text"][:3500]) if pages else ""
    patch = bool(
        re.search(r"patch antenna|rectangular (?:microstrip )?patch|anten vi dai", lead)
    ) and data.get("recognition", {}).get("family", "Patch") in ("Patch", "Array")
    ocr = []
    facts = []
    formulas = []
    seen = set()

    def fact(k, v, p, s, rank):
        v = float(str(v).replace(",", "."))
        if not math.isfinite(v) or v < 1e-9 or v > 1e7 or (k == "er" and v <= 1):
            return
        if (k, v, p, rank) in seen:
            return
        seen.add((k, v, p, rank))
        facts.append(dict(key=k, value=v, page=p, text=s[:260], rank=rank))

    mapping = dict(frequency_ghz="fr", epsilon_r="er", substrate_height_mm="h")
    for k, v, p, loc, s in candidates(data):
        if k in mapping:
            fact(mapping[k], v, p, s, 2)
    for pg in pages:
        p = pg["page"]
        mathinfo = pg.get("math_source", {})
        rows = mathinfo.get("rows") or [
            {"text": s, "x": 0, "y": i} for i, s in enumerate(pg["text"].splitlines())
        ]
        texts = [norm(row["text"]) for row in rows]
        for table in mathinfo.get("tables", []):
            ocr.append(table)
            if not re.search(
                r"in mm|\(mm\)|unit.{0,6}mm",
                table["caption"]
                + " "
                + (pages[p - 2]["text"][-5000:] if p > 1 else ""),
                re.I,
            ):
                continue
            for item in table["rows"]:
                hit = re.fullmatch(
                    r"(W|L|Wsub|Lsub|hsub|Wf|Lf|[WL]\d+)\s+(" + N + ")", item
                )
                if hit and re.search(
                    r"\b" + hit[1] + r"\b",
                    pg["text"] + " " + (pages[p - 2]["text"] if p > 1 else ""),
                ):
                    fact(hit[1], hit[2], p, "OCR • " + item, 1)
        for row in rows:
            s = norm(row["text"])
            if "where " in s and "=" in s:
                texts.append(s.split("where ")[-1])
            if "antenna" in lead:
                for pat, key in [
                    (r"(" + N + r")\s+permittivity", "er"),
                    (r"(" + N + r")\s*mm\s+FR[- ]?4", "h"),
                    (
                        r"(?:target resonance frequency|operate at|utilize at)\s*\(?("
                        + N
                        + r")\s*GHz",
                        "fr",
                    ),
                ]:
                    hit = re.search(pat, s, re.I)
                    if hit:
                        fact(key, hit[1], p, s, 3)
        for clip in mathinfo.get("clips", []):
            parts = " ".join(
                norm(v["text"])
                for v in rows
                if abs(v["y"] - clip["y"]) < 17 and -8 <= v["x"] - clip["x"] < 210
            )
            rhs = None
            if (
                "eeff =" in parts
                and "12" in parts
                and "Wsub" in parts
                and "hsub" in parts
                and "er" in parts
            ):
                k = "eeff"
                rhs = "(er+1)/2+(er-1)/2/sqrt(1+12*hsub/Wsub)"
            elif all(
                v in parts for v in ("0.264", "0.258", "0.8", "eeff", "Wsub", "hsub")
            ):
                m = re.search(r"=\s*(0[.]\d+)\s*hsub", parts)
                if m:
                    k = "dL"
                    rhs = (
                        m[1]
                        + "*hsub*(eeff+0.3)*(Wsub/hsub+0.264)/((eeff-0.258)*(Wsub/hsub+0.8))"
                    )
            elif (
                "Leff =" in parts
                and "2f" in parts
                and "sqrt" in parts
                and "eeff" in parts
            ):
                k = "Leff"
                rhs = "c/(2*fr*sqrt(eeff))"
            if rhs:
                formulas.append(
                    dict(
                        key=k,
                        rhs=rhs,
                        page=p,
                        text=parts,
                        number=clip["number"],
                        mode="Mẫu phân số",
                        image=clip["image"],
                    )
                )

        for table in pg.get("tables", []):
            for row in table["rows"]:
                if (
                    len(row) >= 2
                    and re.fullmatch(SYMBOL, norm(str(row[0])))
                    and re.fullmatch(N + r"\s*mm", str(row[1]).strip(), re.I)
                ):
                    texts.append(norm(str(row[0]) + " = " + str(row[1])))
        for i, s in enumerate(texts):
            if len(s) > 350:
                continue
            for match in re.finditer(
                r"(?<!\w)(er|eeff)\s*=\s*(" + N + r")(?![\w.]|\s*[+*/-])", s
            ):
                fact(match[1], match[2], p, s, 2)
            if patch:
                for pat, k in [
                    (
                        r"(?:resonat(?:ing|e|es)?|operat(?:ing|e))\s+at\s*("
                        + N
                        + r")\s*GHz",
                        "fr",
                    ),
                    (r"dielectric constant[^0-9]{0,14}(" + N + ")", "er"),
                    (
                        r"(?:substrate (?:with |of )?)?("
                        + N
                        + r")\s*mm\s+thick(?:ness)?\b",
                        "h",
                    ),
                    (r"spacing between.{0,40}?(" + N + r")\s*mm", "spacing"),
                    (r"patch width is\s*(" + N + r")\s*mm", "W"),
                ]:
                    m = re.search(pat, s, re.I)
                    if m:
                        fact(
                            k,
                            m[1],
                            p,
                            s,
                            3 if k != "h" or "substrate" in s.lower() else 1,
                        )
                if re.search(
                    r"optimal length of (?:the )?(?:radiating element|patch)", s, re.I
                ):
                    context = " ".join(texts[i : i + 3])
                    m = re.search(r"\bis\s*(" + N + r")\s*mm", context, re.I)
                    if m:
                        fact("L", m[1], p, context, 4)
            for m in re.finditer(
                r"(?<!\w)("
                + SYMBOL
                + r")\s*[=:]\s*("
                + N
                + r")\s*(mm|cm|µm|μm|GHz|MHz|Ω|ohms?)\b",
                s,
                re.I,
            ):
                key = m[1]
                unit = m[3].lower()
                if unit in ("ghz", "mhz") and key != "fr":
                    continue
                if key in ("fr", "er", "Z0", "Redge") and unit in (
                    "cm",
                    "mm",
                    "μm",
                    "µm",
                ):
                    continue
                fact(
                    key,
                    float(m[2])
                    * {"cm": 10, "μm": 0.001, "µm": 0.001, "mhz": 0.001}.get(unit, 1),
                    p,
                    s,
                    2,
                )
            match = re.fullmatch(
                r"(" + SYMBOL + r")\s*=\s*(.+?)(?:\s+\((\d+)\))?\s*[.;]?", s
            )
            if not match:
                continue
            k, rhs, num = match.groups()
            if any(
                f["key"] == k and f["page"] == p and f["mode"] == "Mẫu phân số"
                for f in formulas
            ):
                continue
            if k == "eeff" and rhs.strip() == "(er + 1)":
                continue
            if not re.search(r"[+*/^−-]|sqrt", rhs):
                continue
            try:
                tree(rhs)
            except ValueError:
                continue
            if not any(f["key"] == k and f["rhs"] == rhs for f in formulas):
                formulas.append(
                    dict(
                        key=k,
                        rhs=rhs,
                        page=p,
                        text=s,
                        number=num or "",
                        mode="PDF",
                        image=next(
                            (
                                a["image"]
                                for a in mathinfo.get("clips", [])
                                if a["number"] == num
                            ),
                            None,
                        ),
                    )
                )
        if not patch:
            continue
        for clip in mathinfo.get("clips", []):
            if not clip["broken"]:
                continue
            context = " ".join(
                q["text"]
                for q in rows
                if clip["y"] - 95 <= q["y"] < clip["y"] - 6
                and abs(q["x"] - clip["x"]) < 65
            )
            for key, pat in [
                ("W", r"width"),
                ("L", r"(?:actual |patch )?length"),
                ("y0", r"inset[- ]*feed"),
            ]:
                m = re.search(
                    r"\b" + pat + r"\b[^().]{0,65}\(" + clip["number"] + r"\)",
                    context,
                    re.I,
                )
                if not m:
                    continue
                if not any(f["key"] == key for f in formulas):
                    formulas.append(
                        dict(
                            key=key,
                            rhs=FORMS[key].split(" = ")[1],
                            mode="Mẫu theo ngữ cảnh",
                            page=p,
                            image=clip["image"],
                            number=clip["number"],
                            text=m[0],
                        )
                    )
    return dict(facts=facts, formulas=formulas[:100], patch=patch, ocr=ocr)


def inverse(n, target, env, unknown):
    """Invert a single occurrence through elementary arithmetic."""
    if isinstance(n, ast.Name) and n.id == unknown:
        return target
    if isinstance(n, ast.Call) and n.func.id == "sqrt" and target >= 0:
        return inverse(n.args[0], target**2, env, unknown)
    if not isinstance(n, ast.BinOp):
        raise ValueError()
    left = any(isinstance(v, ast.Name) and v.id == unknown for v in ast.walk(n.left))
    child, other = (n.left, n.right) if left else (n.right, n.left)
    a = evaluate(other, env)
    if isinstance(n.op, ast.Add):
        target -= a
    elif isinstance(n.op, ast.Sub):
        target = target + a if left else a - target
    elif isinstance(n.op, ast.Mult):
        target /= a
    elif isinstance(n.op, ast.Div):
        target = target * a if left else a / target
    else:
        raise ValueError()
    return inverse(child, target, env, unknown)


def solve(report, overrides=None):
    facts = report["facts"]
    values = {}
    conflicts = []
    scoped = {}
    refs = {}
    for f in report["formulas"]:
        for key in re.findall(
            r"\b[A-Za-z][a-zA-Z0-9_]*", re.sub(r"(?<=\d)(?=[A-Za-z])", " ", f["rhs"])
        ):
            refs.setdefault(key, set()).add(f["page"])
    for k in sorted({f["key"] for f in facts}):
        group = [f for f in facts if f["key"] == k]
        if len(refs.get(k, ())) == 1 and re.fullmatch(
            r"[WLSRD][0-9]+|W|L|Wsub|Lsub", k
        ):
            page = next(iter(refs[k]))
            local = [f for f in group if f["page"] == page]
            if local and len(local) < len(group):
                group = local
                scoped[k] = f"Ưu tiên p.{page} cùng công thức"
            elif not local and all(f["page"] > page + 2 for f in group):
                conflicts.append(k)
                continue
        rank = max(f["rank"] for f in group)
        vs = {round(f["value"], 10) for f in group if f["rank"] == rank}
        if len(vs) == 1:
            values[k] = vs.pop()
        else:
            conflicts.append(k)
    for k, v in (overrides or {}).items():
        if (
            k in ("sqrt", "sin", "log")
            or not re.fullmatch(SYMBOL, k)
            or not math.isfinite(v)
            or v < 1e-9
            or v > 1e7
            or (k == "er" and v <= 1)
        ):
            raise ValueError("Kiểm tra " + k)
        values[k] = v
        if k in conflicts:
            conflicts.remove(k)
    env = dict(values, c=C, pi=math.pi)
    if "h" in env and "hsub" not in conflicts:
        env.setdefault("hsub", env["h"])
    calculated = {}
    notes = scoped
    errors = {}

    def put(k, v, note):
        if not math.isfinite(v) or not 0 < v <= 1e7:
            raise ValueError("Kết quả ngoài miền")
        calculated[k] = v
        notes[k] = note
        if k not in conflicts and k not in values:
            env[k] = v

    if report["patch"] and all(k in env for k in ("fr", "er", "h")):
        from antennas.patch.patch_calculator import calculate_rectangular_patch

        try:
            d = calculate_rectangular_patch(env["fr"], env["er"], env["h"])
            for k, field in [
                ("W", "patch_width_mm"),
                ("eeff", "effective_epsilon"),
                ("L", "patch_length_mm"),
            ]:
                put(k, d[field], "UAD • patch chữ nhật")
            put(
                "dL",
                (
                    C / (2 * env["fr"] * math.sqrt(d["effective_epsilon"]))
                    - d["patch_length_mm"]
                )
                / 2,
                "UAD • viền trường",
            )
        except (ValueError, ArithmeticError):
            errors["patch"] = "Kiểm tra fr, er, h"
    if "fr" in env and env["fr"] >= 1e-10:
        env.setdefault("lambda0", C / env["fr"])
    forms = report["formulas"]
    for _ in range(min(len(forms) + 1, 32)):
        previous = len(env)
        for f in forms:
            k = f["key"]
            if sum(g["key"] == k for g in forms) > 1:
                errors[k] = "Nhiều công thức • cần kiểm tra"
                continue
            try:
                if k == "y0" and f["mode"] != "PDF":
                    missing_inputs = [v for v in ("L", "Z0", "Redge") if v not in env]
                    if missing_inputs:
                        raise KeyError(", ".join(missing_inputs))
                    z, r = env["Z0"], env["Redge"]
                    if z >= r:
                        raise ValueError()
                    v = env["L"] / math.pi * math.acos(math.sqrt(z / r))
                else:
                    node = tree(f["rhs"])
                    missing = [
                        a.id
                        for a in ast.walk(node)
                        if isinstance(a, ast.Name)
                        and a.id not in env
                        and a.id not in ("sqrt", "acos", "sin", "cos", "log")
                    ]
                    if (
                        len(missing) == 1
                        and k in values
                        and missing[0] not in conflicts
                    ):
                        symbol = missing[0]
                        guess = inverse(node, values[k], env, symbol)
                        if not math.isclose(
                            evaluate(node, {**env, symbol: guess}), values[k]
                        ):
                            raise ValueError()
                        put(
                            symbol,
                            guess,
                            "Giải ngược • " + k + " • p." + str(f["page"]),
                        )
                    v = evaluate(node, env)
                put(k, v, f["mode"] + f' • p.{f["page"]} ({f["number"]})')
                errors.pop(k, None)
            except KeyError as e:
                errors[k] = "Thiếu " + str(e.args[0])
            except (ValueError, ArithmeticError):
                errors[k] = "Kiểm tra miền giá trị"
        if len(env) == previous:
            break
    return dict(
        inputs=values,
        calculated=calculated,
        selected={
            **{k: v for k, v in calculated.items() if k not in conflicts},
            **values,
        },
        notes=notes,
        errors=errors,
        conflicts=conflicts,
        overrides=overrides or {},
    )
