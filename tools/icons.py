#!/usr/bin/env python3
"""Writes src/icon.blood: the original's line icons, with square corners and with round ones."""

def num(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return s if s != "-0" else "0"

def circle(cx, cy, r):
    return f"M{num(cx-r)} {num(cy)}a{num(r)} {num(r)} 0 1 0 {num(2*r)} 0a{num(r)} {num(r)} 0 1 0 {num(-2*r)} 0"

def box(x, y, w, h, r):
    if r <= 0:
        return f"M{num(x)} {num(y)}h{num(w)}v{num(h)}h{num(-w)}z"
    x2, y2 = x + w, y + h
    return (f"M{num(x+r)} {num(y)}H{num(x2-r)}Q{num(x2)} {num(y)} {num(x2)} {num(y+r)}V{num(y2-r)}Q{num(x2)} {num(y2)} {num(x2-r)} {num(y2)}"
            f"H{num(x+r)}Q{num(x)} {num(y2)} {num(x)} {num(y2-r)}V{num(y+r)}Q{num(x)} {num(y)} {num(x+r)} {num(y)}Z")

def icons(r):
    page = "M6 3h8l4 4v14H6zM14 3v4h4" if r <= 0 else "M8 3H14L18 7V19Q18 21 16 21H8Q6 21 6 19V5Q6 3 8 3ZM14 3v4h4"
    folder = "M3 6h7l2 2h9v11H3z" if r <= 0 else "M3 8Q3 6 5 6H10L12 8H19Q21 8 21 10V17Q21 19 19 19H5Q3 19 3 17Z"
    arrow, up = "M6 4v16M3 17l3 3 3-3", "M6 20V4M3 7l3-3 3 3"
    return [
        ("File", page), ("Folder", folder), ("Documents", page + "M9 12h6M9 16h6"), ("Downloads", "M12 4v11M7 10l5 5 5-5M4 20h16"),
        ("Pictures", box(3, 5, 18, 14, r) + "M3 16l5-5 4 4 3-3 6 6" + circle(16, 9, 1.5)),
        ("Music", "M9 17V5l11-2v12" + circle(6.5, 17, 2.5) + circle(17.5, 15, 2.5)),
        ("Videos", box(3, 5, 18, 14, r) + "M10 9v6l5-3z"),
        ("Archive", box(3, 4, 18, 16, r) + "M3 9h18M12 9v8M9.5 12h2.5M12 15h2.5"),
        ("Disc", circle(12, 12, 9) + circle(12, 12, 2.5) + "M6.7 10.6A5.5 5.5 0 0 1 10.6 6.7M17.3 13.4A5.5 5.5 0 0 1 13.4 17.3"),
        ("Code", "M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"),
        ("Spreadsheet", box(3, 4, 18, 16, r) + "M3 9.5h18M3 14.5h18M9 9.5v10.5M15 9.5v10.5"),
        ("Presentation", box(3, 4, 18, 12, r) + "M12 16v3M8 21l4-2 4 2M7.5 13v-2M12 13v-5M16.5 13v-3.5"),
        ("Font", "M5.5 20L12 4l6.5 16M7.5 15h9M4 20h3.5M16.5 20h3.5"),
        ("Database", "M4.5 6.5a7.5 2.5 0 1 0 15 0a7.5 2.5 0 1 0 -15 0M4.5 6.5v11M19.5 6.5v11M4.5 12a7.5 2.5 0 0 0 15 0M4.5 17.5a7.5 2.5 0 0 0 15 0"),
        ("Package", "M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12L4 7.5"),
        ("Executable", box(3, 4, 18, 16, r) + "M7 10l3 2.5L7 15M12 15h5"),
        ("Recent", circle(12, 12, 9) + "M12 7v5l3 2"), ("Trash", "M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"),
        ("Drive", box(3, 6, 18, 12, r) + "M7 14h2"), ("Eject", "M12 5l7 8H5zM5 18h14"), ("Mount", "M12 14l7-8H5zM5 18h14"),
        ("Peer", box(4, 4, 16, 11, r) + "M9 20h6M12 15v5"),
        ("Tailnet", circle(12, 5, 2.5) + circle(5, 18, 2.5) + circle(19, 18, 2.5) + "M10.8 7.2L6.2 15.8M13.2 7.2l4.6 8.6M7.5 18h9"),
        ("Back", "M15 6l-6 6 6 6"), ("Forward", "M9 6l6 6-6 6"), ("Filter", "M4 5h16l-6 7v6l-4 2v-8z"),
        ("Grid", box(4, 4, 6, 6, r / 2) + box(14, 4, 6, 6, r / 2) + box(4, 14, 6, 6, r / 2) + box(14, 14, 6, 6, r / 2)),
        ("List", "M4 6h16M4 12h16M4 18h16"), ("Columns", box(3, 4, 18, 16, r) + "M9 4v16M15 4v16"),
        ("SortName", arrow + "M12 11l3-7 3 7M13.2 8.4h3.6M12 14h6l-6 6h6"),
        ("SortKind", arrow + circle(16.5, 7.5, 3) + box(13.5, 14, 6, 6, r / 2)),
        ("SortNewest", arrow + circle(16.5, 12, 5) + "M16.5 9v3.2l2.2 1.4"), ("SortOldest", up + circle(16.5, 12, 5) + "M16.5 9v3.2l2.2 1.4"),
        ("SortSize", arrow + "M12 6h9M12 12h6.5M12 18h4"),
        ("Play", "M8 5v14l11-7z"), ("Pause", "M8 5v14M16 5v14"), ("Open", "M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"),
        ("Audio", "M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2"), ("Check", "M5 12l5 5 9-10"), ("Close", "M6 6l12 12M18 6L6 18"),
        # Not the original's: what a text button or a picture made of several shapes was there.
        ("Spin", "M12 3A9 9 0 1 1 3 12"), ("DiscShine", "M4.66 11.35A7.36 7.36 0 0 1 8.89 5.32M19.25 10.72A7.36 7.36 0 0 1 17.21 17.21"),
        ("Up", "M12 20V5M6 11l6-6 6 6"), ("Search", circle(10.5, 10.5, 6.5) + "M15.5 15.5L20 20"),
        ("Hidden", "M2 12Q7 5 12 5Q17 5 22 12Q17 19 12 19Q7 19 2 12Z" + circle(12, 12, 2.5)),
        ("More", circle(5, 12, 0.6) + circle(12, 12, 0.6) + circle(19, 12, 0.6)), ("Sidebar", box(3, 5, 18, 14, r) + "M9 5v14"),
        ("Copy", box(8, 8, 12, 12, r / 2) + "M16 8V4H4v12h4"),
        ("Cut", circle(6, 18, 2.5) + circle(18, 18, 2.5) + "M7.8 16.2L18 4M16.2 16.2L6 4"),
        ("Duplicate", box(8, 8, 12, 12, r / 2) + "M16 8V4H4v12h4M14 11v6M11 14h6"),
        ("Compress", box(6, 3, 12, 18, r / 2) + "M12 3v2M12 7v2M12 11v2M10.5 15h3v3h-3z"),
        ("Share", "M12 15V3M8 7l4-4 4 4M6 11H5v10h14V11h-1"), ("Paste", box(6, 5, 12, 16, r / 2) + "M9 5V3h6v2"),
    ]

NAMES = {"file": "File", "folder": "Folder", "documents": "Documents", "downloads": "Downloads", "pictures": "Pictures", "music": "Music", "videos": "Videos",
    "archive": "Archive", "disc": "Disc", "code": "Code", "spreadsheet": "Spreadsheet", "presentation": "Presentation", "font": "Font", "database": "Database",
    "package": "Package", "executable": "Executable", "recent": "Recent", "trash": "Trash", "drive": "Drive", "eject": "Eject", "mount": "Mount", "peer": "Peer",
    "tailnet": "Tailnet", "back": "Back", "forward": "Forward", "filter": "Filter", "grid": "Grid", "list": "List", "columns": "Columns", "play": "Play",
    "pause": "Pause", "open": "Open", "audio": "Audio", "check": "Check", "close": "Close"}

square, rounded = icons(0), icons(2)
out = ["/// Folio's line icons on a grid of 24, as paths. tools/icons.py writes this file.", "namespace folio.icon", "", "@derive(Copy, Eq)", "pub enum Icon {"]
names = [n for n, _ in square]
for i in range(0, len(names), 12):
    out.append("    " + ", ".join(names[i:i + 12]) + ",")
out += ["}", "", "pub struct Drawing { pub square: str, pub round: str }", "", "/// In the order above.", f"pub const PATHS: [Drawing; {len(names)}] = ["]
for (n, a), (_, b) in zip(square, rounded):
    out.append(f'    Drawing {{ square: "{a}", round: "{b if b != a else ""}" }},')
out += ["]", "", "/// An icon by the name a plugin calls it.", "pub fn named(name: str) -> Icon {", "    match name {"]
for k, v in NAMES.items():
    if k != "file":
        out.append(f'        "{k}" => .{v},')
out += ["        _ => .File,", "    }", "}", "", "pub fn Icon.number(i: Icon) -> u32 {", "    match i {"]
for i, n in enumerate(names):
    out.append(f"        .{n} => {i},")
out += ["    }", "}", ""]
open("src/icon.blood", "w").write("\n".join(out))
