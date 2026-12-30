"""Build one snapshot for all three writers. No solver calls."""
from core.vi import vi as _vi

import hashlib
import json
import math
from datetime import datetime
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from matplotlib import cm
from matplotlib.figure import Figure

from core.config import DEMO_DIR, VERSION
from radiation.pattern import beam, db, read_ffs
from results.data import bands, read_csv, read_project

DEMO = [DEMO_DIR / n for n in ("demo.json", "demo_s11.csv", "demo_pattern.ffs")]


def fmt(v):
    if v is None:
        return "—"
    if isinstance(v, (float, np.floating)):
        if math.isnan(v):
            return "—"
        if math.isinf(v):
            return "−∞" if v < 0 else "∞"
        return f"{v:.7g}"
    return str(v)


def width(cut):
    _, l, r = beam(cut)
    return None if l is None or r is None else l + r


def design_rows(obj):
    d = obj.get("design", obj)
    if not d.get("antenna_type"):
        raise ValueError("JSON thiếu antenna_type. Chọn thiết kế UAD hoặc .setup.json.")
    rows = [
        ("Loại anten", d["antenna_type"], ""),
        ("Vật liệu", d.get("material_name"), ""),
    ]
    fields = {
        **d,
        **(d.get("parameters") or {}),
        **(d.get("calculated_dimensions") or {}),
    }
    for key, label in [
        ("frequency_ghz", "Tần số thiết kế"),
        ("geometry_mode", "Chế độ"),
        ("axis", "Trục anten"),
        ("substrate", "Vật liệu nền"),
        ("conductor", "Kim loại"),
        ("feed_clearance_mm", "Khe hai bên đường cấp (mỗi bên)"),
        ("slot_width_mm", "Rộng rãnh chính"),
        ("slot_depth_mm", "Sâu rãnh chính"),
        ("child_width_mm", "Rộng rãnh con"),
        ("child_depth_mm", "Sâu rãnh con"),
        ("tip_width_mm", "Rộng bậc trong"),
        ("tip_depth_mm", "Sâu bậc trong"),
        ("pattern_ratio", "Tỉ lệ vùng fractal"),
        ("order", "Bậc fractal"),
        ("segments_per_arm", "Số đoạn mỗi nhánh"),
        ("step_mm", "Bước lưới"),
        ("width_mm", "Bề rộng dải dẫn"),
        ("thickness_mm", "Độ dày dải dẫn"),
        ("clearance_mm", "Bước trừ bề rộng"),
        ("span_x_mm", "Kích thước X"),
        ("span_y_mm", "Kích thước Y"),
        ("element_count", "Tổng số phần tử"),
        ("directors", "Số thanh dẫn hướng"),
        ("reflector_mm", "Chiều dài thanh phản xạ"),
        ("driven_mm", "Chấn tử cấp nguồn gồm khe"),
        ("director_mm", "Chiều dài mỗi thanh dẫn hướng"),
        ("rear_spacing_mm", "Phản xạ đến chấn tử"),
        ("first_spacing_mm", "Chấn tử đến thanh dẫn hướng đầu"),
        ("pitch_mm", "Bước thanh dẫn hướng"),
        ("array_span_mm", "Khoảng cách hai tâm ngoài cùng"),
        ("rod_length_mm", "Chiều dài thanh"),
        ("tip_height_mm", "Độ cao đỉnh so với mặt đất"),
        ("ground_shape", "Dạng mặt đất"),
        ("ground_thickness_mm", "Chiều dày mặt đất"),
        ("arm_length_mm", "Chiều dài mỗi nhánh"),
        ("radius_mm", "Bán kính dây"),
        ("gap_mm", "Khe cấp nguồn"),
        ("total_length_mm", "Chiều dài cả khe"),
        ("length_factor", "Hệ số chiều dài"),
        ("wavelength_mm", "Bước sóng tự do"),
        ("epsilon_r", "Hằng số điện môi"),
        ("tan_delta", "tan δ"),
        ("substrate_height_mm", "Chiều dày đế"),
        ("copper_thickness_mm", "Chiều dày đồng"),
        ("patch_length_mm", "Chiều dài miếng bức xạ"),
        ("patch_width_mm", "Chiều rộng miếng bức xạ"),
        ("patch_radius_mm", "Bán kính miếng bức xạ"),
        ("ground_length_mm", "Chiều dài mặt đất"),
        ("ground_width_mm", "Chiều rộng mặt đất"),
        ("ground_radius_mm", "Bán kính mặt đất"),
        ("feed_width_mm", "Chiều rộng đường cấp"),
        ("feed_length_mm", "Chiều dài đường cấp"),
    ]:
        if (
            fields.get("antenna_type") == "slot_patch_1" or "pattern_ratio" in fields
        ) and key.startswith(("child_", "tip_")):
            continue
        if key in fields:
            rows.append(
                (
                    label,
                    fields[key],
                    "mm"
                    if key.endswith("_mm")
                    else "GHz"
                    if key.endswith("_ghz")
                    else "",
                )
            )
    sim = obj.get("simulation", {})
    for k, label, u in [
        ("low", "Đầu dải", "GHz"),
        ("high", "Cuối dải", "GHz"),
        ("impedance", "Trở kháng", "Ω"),
        ("mesh", "Lưới", ""),
        ("monitors_GHz", "Tần số theo dõi", "GHz"),
    ]:
        if k in sim:
            rows.append((label, sim[k], u))
    return rows


def snapshot(title="", author="", design=None, s11=None, ffs=(), unit="GHz"):
    if not (design or s11 or ffs):
        raise ValueError("Cần ít nhất một nguồn dữ liệu.")
    obj = json.loads(Path(design).read_text(encoding="utf-8-sig")) if design else {}
    geometry = design_rows(obj) if design else []
    sources = [Path(x) for x in [design, s11, *ffs] if x]
    hashes = {hashlib.sha256(p.read_bytes()).digest() for p in DEMO}
    demo = obj.get("demo") or any(
        p.name.startswith("demo_")
        or (
            p.stat().st_size in {f.stat().st_size for f in DEMO}
            and hashlib.sha256(p.read_bytes()).digest() in hashes
        )
        for p in sources
    )
    tag = (
        "DỮ LIỆU MẪU • Chỉ kiểm tra chức năng"
        if demo
        else f"UAD v{VERSION} • Báo cáo anten"
    )
    title = title.strip() or obj.get("design", obj).get("name") or sources[0].stem
    info = [
        ("Thiết kế", title, ""),
        ("Người lập", author.strip() or "—", ""),
        ("Ngày lập", datetime.now().strftime("%d/%m/%Y %H:%M"), ""),
        ("JSON", Path(design).name if design else "Chưa nạp", ""),
        ("S11", Path(s11).name if s11 else "Chưa nạp", ""),
    ]
    pts, intervals, patterns, ff, cuts = [], [], [], [], []
    if s11:
        if Path(s11).suffix.lower() == ".cst":
            pts, trace = read_project(s11, unit)
            info.append(("Đường dữ liệu CST", trace, unit))
        else:
            pts = read_csv(s11)
        m = min(pts, key=lambda p: abs(p.s))
        intervals = [
            (l, r, None if l is None or r is None else (r - l) * 1000, p.f, p.db)
            for l, r, p in bands(pts)
        ]
        info.extend(
            [
                ("Tần số tại S11 nhỏ nhất", m.f, "GHz"),
                ("S11 nhỏ nhất", m.db, "dB"),
                ("VSWR tại điểm đó", m.vswr, ""),
                ("Số dải ≤ −10 dB", len(intervals), ""),
            ]
        )
    for index, path in enumerate(ffs, 1):
        for p in read_ffs(path):
            name = f"{index}. {Path(path).name}"
            patterns.append((name, p))
            s = p.summary
            a, b = p.cut(0), p.cut(90)
            ff.append(
                (
                    name,
                    p.GHz,
                    s.D_peak_dBi,
                    s.Gain_peak_dBi,
                    s.Realized_peak_dBi,
                    s.Radiation_pct,
                    s.Total_pct,
                    s.Theta_deg,
                    s.Phi_deg,
                    width(a),
                    width(b),
                )
            )
            cuts.extend(
                (name, p.GHz, i * 360 / len(a), x, y)
                for i, (x, y) in enumerate(zip(db(a), db(b)))
            )
    info.append(("Số bộ trường xa", len(ff), ""))
    if ff:
        peak = max(ff, key=lambda r: r[4])
        info.extend(
            [
                ("Độ lợi thực tế lớn nhất", peak[4], "dBi"),
                ("Tần số tương ứng", peak[1], "GHz"),
                ("Nguồn trường xa", peak[0], ""),
            ]
        )
    return (
        tag,
        title,
        [
            info,
            geometry,
            [(p.f, p.db, p.vswr, p.s.real, p.s.imag) for p in pts],
            intervals,
            ff,
            cuts,
        ],
        patterns,
    )


def png(fig):
    out = BytesIO()
    fig.savefig(out, format="png", dpi=160, bbox_inches="tight")
    return out.getvalue()


def sweep(rows):
    fig = Figure(figsize=(7.6, 3.8), tight_layout=True)
    f, s, v = np.asarray(rows).T[:3]
    for i, (y, label, c) in enumerate(
        [(s, "S11 (dB)", "#176188"), (v, "VSWR", "#00796b")], 1
    ):
        ax = fig.add_subplot(2, 1, i)
        ax.plot(f, np.where(np.isfinite(y), y, np.nan), color=c, lw=2)
        ax.grid(alpha=0.25)
        ax.set_ylabel(_vi(label))
        if i == 1:
            ax.axhline(-10, color="#ac4b24", ls="--")
        else:
            ax.set_xlabel(_vi("GHz"))
    return png(fig)


def radiation(p):
    fig = Figure(figsize=(8, 3.8))
    ax = fig.add_subplot(121, projection="polar")
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    for phi, color in [(0, "#176188"), (90, "#bb5120")]:
        y = np.maximum(db(p.cut(phi)), -30)
        ax.plot(
            np.linspace(0, 2 * np.pi, len(y) + 1),
            np.r_[y, y[0]],
            label=_vi(f"φ = {phi}°"),
            color=color,
        )
    ax.set_ylim(-30, 0)
    ax.set_yticks([-20, -10, 0])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
    ax = fig.add_subplot(122, projection="3d")
    x, y, z, u = p.mesh()
    r = np.clip(1 + db(u) / 30, 0, 1)
    ax.plot_surface(
        x * r, y * r, z * r, facecolors=cm.viridis(r), shade=False, rcount=96, ccount=96
    )
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1), xlabel="X", ylabel="Y", zlabel="Z")
    ax.set_box_aspect((1, 1, 1))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    return png(fig)


def sections(data):
    tag, title, (info, geo, pts, bw, ff, cuts), patterns = data
    header = ("Thông số", "Giá trị", "Đơn vị")
    yield (
        title,
        header,
        info,
        "Các nguồn do người dùng chọn. Cần đối chiếu thiết kế, lần chạy và cổng kích thích trước khi sử dụng.",
        None,
    )
    if geo:
        yield "Thông số thiết kế", header, [(k,_vi(v),u) for k,v,u in geo], "Kích thước lấy từ JSON đã lưu.", None
    if pts:
        yield (
            "Phối hợp trở kháng",
            ("Dưới (GHz)", "Trên (GHz)", "BW (MHz)", "Tần số tại cực tiểu (GHz)", "Cực tiểu (dB)"),
            bw,
            (
                "Đường đứt nét là ngưỡng −10 dB. Thiếu cạnh trong dải quét thì không tính độ rộng."
                if bw
                else "Không có điểm nào đạt S11 ≤ −10 dB."
            )
            + " Đồ thị bỏ qua giá trị vô hạn.",
            sweep(pts),
        )
    for row, (_, p) in zip(ff, patterns):
        labels = [
            "Nguồn",
            "Tần số",
            "Độ định hướng đỉnh",
            "Độ lợi đỉnh",
            "Độ lợi thực tế đỉnh",
            "Hiệu suất bức xạ",
            "Hiệu suất tổng",
            "θ tại đỉnh",
            "φ tại đỉnh",
            "HPBW mặt XZ",
            "HPBW mặt YZ",
        ]
        yield (
            f"Bức xạ tại {fmt(p.GHz)} GHz",
            header,
            list(
                zip(
                    labels,
                    row,
                    ["", "GHz", "dBi", "dBi", "dBi", "%", "%", "°", "°", "°", "°"],
                )
            ),
            (
                "Hệ trục FFS. Góc 0° theo +Z. Bán kính và màu theo công suất tương đối từ −30 đến 0 dB. HPBW tính theo đỉnh từng lát cắt. Dấu — chỉ giá trị chưa xác định."
            ),
            radiation(p),
        )


def generate(folder, formats=("docx", "pdf", "xlsx"), **kwargs):
    from .writers import excel, pdf, word

    if not formats or set(formats) - {"docx", "pdf", "xlsx"}:
        raise ValueError("Chọn định dạng xuất.")
    data = snapshot(**kwargs)
    folder = Path(folder).expanduser()
    folder.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder) as tmp:
        root = Path(tmp) / "report"
        root.mkdir()
        pages = list(sections(data)) if set(formats) - {"xlsx"} else []
        for ext, writer in [("docx", word), ("pdf", pdf), ("xlsx", excel)]:
            if ext in formats:
                writer(root / ("UAD_Report." + ext), data, pages)
        dest = folder / datetime.now().strftime("UAD_%Y%m%d_%H%M%S_%f")
        root.rename(dest)
        return dest
