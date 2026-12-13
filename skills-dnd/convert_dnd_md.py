#!/usr/bin/env python3
"""Convert D&D Manual del Jugador 2024 PDF to structured Markdown.

Strategy (token-efficient, disk-first):
- Extract text page-by-page with pdftotext (layout + raw fallback)
- Split into chapter files with anchors and local TOCs
- Detect table-like blocks and emit Markdown tables when possible
- Extract only high-value images (cover + chapter openers + large art)
- Write everything under Manual_Jugador_2024_MD/
"""

from __future__ import annotations

import glob
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

OUT = Path("/home/seba/Documents/Manual_Jugador_2024_MD")
PDF = Path(glob.glob("/home/seba/Documents/*.pdf")[0])
TOTAL_PAGES = 388
# Printed page N is at PDF page N+2 (cover/front matter offset)
OFFSET = 2

# Major sections: (slug, title, pdf_start, pdf_end_inclusive)
SECTIONS = [
    ("00-portada-creditos", "Portada y créditos", 1, 4),
    ("01-indice", "Índice general", 5, 5),
    ("02-bienvenida", "Bienvenida a la aventura", 6, 7),
    ("03-cap1-como-jugar", "Capítulo 1 — Cómo jugar", 8, 33),
    ("04-cap2-crear-personaje", "Capítulo 2 — Crear un personaje", 34, 49),
    ("05-cap3-clases", "Capítulo 3 — Clases de personaje", 50, 177),
    ("06-cap4-origenes", "Capítulo 4 — Orígenes de personaje", 178, 199),
    ("07-cap5-dotes", "Capítulo 5 — Dotes", 200, 213),
    ("08-cap6-equipo", "Capítulo 6 — Equipo", 214, 235),
    ("09-cap7-conjuros", "Capítulo 7 — Conjuros", 236, 345),
    ("10-apendice-a-multiverso", "Apéndice A — El multiverso", 346, 347),
    ("11-apendice-b-criaturas", "Apéndice B — Perfiles de criaturas", 348, 361),
    ("12-apendice-c-glosario", "Apéndice C — Glosario de reglas", 362, 379),
    ("13-indice-terminos", "Índice de términos", 380, 388),
]

# Pages likely to hold important full-page / opener art (PDF pages)
KEY_IMAGE_PAGES = {
    1: "portada",
    3: "titulo",
    6: "bienvenida",
    8: "cap1-opener",
    34: "cap2-opener",
    50: "cap3-opener",
    178: "cap4-opener",
    200: "cap5-opener",
    214: "cap6-opener",
    236: "cap7-opener",
    346: "apendice-a",
    348: "apendice-b",
    362: "apendice-c",
}


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=False, capture_output=True, text=True, **kw)


def extract_page_text(page: int) -> str:
    # Prefer layout for tables; fall back to raw if nearly empty
    r = run(["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(PDF), "-"])
    text = r.stdout or ""
    if len(text.strip()) < 40:
        r2 = run(["pdftotext", "-f", str(page), "-l", str(page), "-raw", str(PDF), "-"])
        text = r2.stdout or text
    return text.replace("\x0c", "").rstrip() + "\n"


def clean_lines(text: str) -> list[str]:
    lines = text.splitlines()
    out = []
    for ln in lines:
        # drop isolated page numbers
        if re.fullmatch(r"\s*\d{1,3}\s*", ln):
            continue
        # drop very short decorative lines of only symbols
        if re.fullmatch(r"[\s\-_=·•|]+", ln):
            continue
        out.append(ln.rstrip())
    # collapse 3+ blank lines
    cleaned: list[str] = []
    blanks = 0
    for ln in out:
        if not ln.strip():
            blanks += 1
            if blanks <= 2:
                cleaned.append("")
        else:
            blanks = 0
            cleaned.append(ln)
    return cleaned


HEADING_RE = re.compile(
    r"^(?:"
    r"CAP[IÍ]TULO\s+\d+.*|"
    r"AP[EÉ]NDICE\s+[A-C].*|"
    r"BIENVENIDA A LA AVENTURA|"
    r"CR[EÉ]DITOS|"
    r"ÍNDICE(?:\s+DE\s+T[EÉ]RMINOS)?|"
    r"PARTE\s+[IVXLC]+.*"
    r")$",
    re.I,
)

SUBHEAD_RE = re.compile(
    r"^(?:"
    r"[A-ZÁÉÍÓÚÜÑ][A-ZÁÉÍÓÚÜÑ0-9 ,.'’\-–—/()]{3,80}"
    r")$"
)

# Section-like titles in Title Case / mixed that appear alone
SECTION_LIKE = re.compile(
    r"^(?:[A-ZÁÉÍÓÚÜÑ][\wÁÉÍÓÚÜÑáéíóúüñ'’\-]+(?:\s+[A-ZÁÉÍÓÚÜÑa-záéíóúüñ][\wÁÉÍÓÚÜÑáéíóúüñ'’\-]*){0,8})$"
)


def looks_like_allcaps_heading(ln: str) -> bool:
    s = ln.strip()
    if len(s) < 4 or len(s) > 90:
        return False
    letters = [c for c in s if c.isalpha()]
    if len(letters) < 4:
        return False
    upper = sum(1 for c in letters if c.isupper())
    if upper / len(letters) < 0.85:
        return False
    # avoid pure Roman / single words that are too short noise
    if s.count(" ") == 0 and len(s) < 6:
        return False
    return True


def slugify(s: str) -> str:
    s = s.lower().strip()
    repl = {
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u", "ñ": "n",
        "à": "a", "è": "e", "ì": "i", "ò": "o", "ù": "u",
    }
    for a, b in repl.items():
        s = s.replace(a, b)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")[:60] or "seccion"


def is_tableish_block(lines: list[str]) -> bool:
    if len(lines) < 3:
        return False
    # multiple spaces / columns
    multi_space = sum(1 for ln in lines if re.search(r"\S\s{2,}\S", ln))
    pipes = sum(1 for ln in lines if ln.count("|") >= 2)
    tabs = sum(1 for ln in lines if "\t" in ln)
    nums = sum(1 for ln in lines if re.search(r"\d", ln))
    return (multi_space >= max(3, len(lines) // 2) and nums >= 2) or pipes >= 3 or tabs >= 3


def block_to_md_table(lines: list[str]) -> str | None:
    """Best-effort conversion of space-aligned columns to a MD table."""
    rows = []
    for ln in lines:
        if not ln.strip():
            continue
        # split on 2+ spaces
        cols = [c.strip() for c in re.split(r"\s{2,}", ln.strip()) if c.strip()]
        if len(cols) >= 2:
            rows.append(cols)
    if len(rows) < 2:
        return None
    # normalize column count to mode of first rows
    width = max(len(r) for r in rows[:8])
    if width < 2 or width > 12:
        return None
    norm = []
    for r in rows:
        if len(r) < 2:
            continue
        if len(r) < width:
            r = r + [""] * (width - len(r))
        elif len(r) > width:
            r = r[: width - 1] + [" ".join(r[width - 1 :])]
        # escape pipes
        r = [c.replace("|", "\\|") for c in r]
        norm.append(r)
    if len(norm) < 2:
        return None
    header = norm[0]
    body = norm[1:]
    # if header looks numeric-only, synthesize headers
    if all(re.fullmatch(r"[\d+\-–—./]+", c or "x") for c in header):
        header = [f"Col{i+1}" for i in range(width)]
        body = norm
    out = []
    out.append("| " + " | ".join(header) + " |")
    out.append("| " + " | ".join(["---"] * width) + " |")
    for r in body[:80]:  # cap huge tables
        out.append("| " + " | ".join(r) + " |")
    if len(body) > 80:
        out.append(f"| … | ({len(body) - 80} filas más omitidas en vista) |")
    return "\n".join(out)


def lines_to_markdown(lines: list[str], section_title: str, page_start: int) -> tuple[str, list[dict]]:
    """Convert page lines into markdown. Returns (md, toc_entries)."""
    md: list[str] = []
    toc: list[dict] = []
    i = 0
    n = len(lines)
    current_page = page_start
    seen_h1 = False

    while i < n:
        ln = lines[i]
        raw = ln.strip()

        # form feed markers we may inject
        mpage = re.match(r"^<!--\s*page:(\d+)\s*-->$", raw)
        if mpage:
            current_page = int(mpage.group(1))
            md.append(f"\n<a id=\"p{current_page}\"></a>\n")
            md.append(f"<!-- PDF p.{current_page} · impresa ~{max(1, current_page - OFFSET)} -->\n")
            i += 1
            continue

        if not raw:
            md.append("")
            i += 1
            continue

        # Major heading
        if HEADING_RE.match(raw) or (looks_like_allcaps_heading(raw) and len(raw) > 8):
            level = 1 if (HEADING_RE.match(raw) or not seen_h1) else 2
            if level == 1:
                seen_h1 = True
            sid = slugify(raw)
            md.append(f"{'#' * (level + 1)} {raw} {{#{sid}}}\n")
            toc.append({"level": level, "title": raw, "anchor": sid, "page": current_page})
            i += 1
            continue

        # Collect potential table block
        if re.search(r"\S\s{2,}\S", ln):
            block = [ln]
            j = i + 1
            while j < n:
                nxt = lines[j]
                if not nxt.strip():
                    # allow one blank inside table
                    if j + 1 < n and re.search(r"\S\s{2,}\S", lines[j + 1]):
                        block.append(nxt)
                        j += 1
                        continue
                    break
                if re.search(r"\S\s{2,}\S", nxt) or re.match(r"^\s{2,}\S", nxt):
                    block.append(nxt)
                    j += 1
                else:
                    break
            content_lines = [b for b in block if b.strip()]
            if is_tableish_block(content_lines):
                table = block_to_md_table(content_lines)
                if table:
                    md.append("")
                    md.append(table)
                    md.append("")
                    i = j
                    continue

        # Bullet-ish
        if re.match(r"^[•·▪◦‣-]\s+", raw) or re.match(r"^\*\s+", raw):
            md.append("- " + re.sub(r"^[•·▪◦‣\*-]\s+", "", raw))
            i += 1
            continue

        # Numbered
        if re.match(r"^\d+[\.)]\s+\S", raw):
            md.append(re.sub(r"^(\d+)[\.)]\s+", r"\1. ", raw))
            i += 1
            continue

        # Subheading heuristic: short line, next line blank or paragraph
        if (
            4 <= len(raw) <= 70
            and not raw.endswith(".")
            and not raw.endswith(",")
            and looks_like_allcaps_heading(raw)
        ):
            sid = slugify(raw)
            md.append(f"\n### {raw} {{#{sid}}}\n")
            toc.append({"level": 2, "title": raw, "anchor": sid, "page": current_page})
            i += 1
            continue

        # Normal paragraph text — join soft-wrapped lines lightly
        para = [raw]
        j = i + 1
        while j < n:
            nxt = lines[j].strip()
            if not nxt:
                break
            if nxt.startswith("<!--"):
                break
            if HEADING_RE.match(nxt) or looks_like_allcaps_heading(nxt):
                break
            if re.search(r"\S\s{2,}\S", lines[j]) and is_tableish_block(
                [lines[j]] + ([lines[j + 1]] if j + 1 < n else [])
            ):
                break
            if re.match(r"^[•·▪◦‣\*-]\s+", nxt) or re.match(r"^\d+[\.)]\s+\S", nxt):
                break
            # likely continuation if previous doesn't end sentence hard and nxt starts lower
            if para[-1].endswith(("-", "—", ",")) or (
                not para[-1].endswith((".", ":", ";", "?", "!")) and nxt[:1].islower()
            ):
                para.append(nxt)
                j += 1
                continue
            break
        md.append(" ".join(para))
        md.append("")
        i = j if j > i + 1 else i + 1

    body = "\n".join(md)
    # tidy
    body = re.sub(r"\n{4,}", "\n\n\n", body)
    return body, toc


def extract_key_images(img_dir: Path) -> list[tuple[int, str, Path]]:
    """Rasterize selected pages to PNG (important art only)."""
    img_dir.mkdir(parents=True, exist_ok=True)
    results = []
    # cover at higher res; others medium
    for page, name in sorted(KEY_IMAGE_PAGES.items()):
        out_prefix = img_dir / f"{page:03d}-{name}"
        dpi = 120 if page == 1 else 100
        r = run(
            [
                "pdftoppm",
                "-f",
                str(page),
                "-l",
                str(page),
                "-png",
                "-r",
                str(dpi),
                "-singlefile",
                str(PDF),
                str(out_prefix),
            ]
        )
        png = Path(str(out_prefix) + ".png")
        if png.exists() and png.stat().st_size > 1000:
            results.append((page, name, png))
            print(f"  img ok p{page} -> {png.name} ({png.stat().st_size // 1024} KB)")
        else:
            print(f"  img fail p{page}: {(r.stderr or '')[:120]}")
    return results


def write_section(
    slug: str,
    title: str,
    start: int,
    end: int,
    images_by_page: dict[int, list[Path]],
) -> tuple[Path, list[dict], int]:
    print(f"[{slug}] pages {start}-{end}…")
    all_lines: list[str] = []
    for p in range(start, end + 1):
        all_lines.append(f"<!-- page:{p} -->")
        page_lines = clean_lines(extract_page_text(p))
        all_lines.extend(page_lines)
        all_lines.append("")

    body, toc = lines_to_markdown(all_lines, title, start)

    # Inject images near their page anchors
    for p, paths in images_by_page.items():
        if start <= p <= end:
            for path in paths:
                rel = os.path.relpath(path, OUT)
                img_md = f"\n![{title} — {path.stem}]({rel})\n"
                anchor = f'<a id="p{p}"></a>'
                if anchor in body:
                    body = body.replace(anchor, anchor + "\n" + img_md, 1)
                else:
                    body = img_md + "\n" + body

    # Local TOC
    local_toc_lines = ["## Contenido de esta sección", ""]
    for e in toc:
        if e["level"] <= 2:
            pad = "  " * (e["level"] - 1)
            local_toc_lines.append(
                f"{pad}- [{e['title']}](#{e['anchor']}) · p.PDF {e['page']}"
            )
    if len(local_toc_lines) == 2:
        local_toc_lines.append("_Sin subapartados detectados automáticamente._")
    local_toc_lines.append("")

    header = [
        f"# {title}",
        "",
        f"> Fuente: `{PDF.name}`  ",
        f"> Páginas PDF: **{start}–{end}** · páginas impresas aprox. **{max(1, start - OFFSET)}–{max(1, end - OFFSET)}**",
        "",
        "[← Índice general](README.md)",
        "",
        *local_toc_lines,
        "---",
        "",
    ]
    out_path = OUT / f"{slug}.md"
    out_path.write_text("\n".join(header) + body + "\n", encoding="utf-8")
    chars = out_path.stat().st_size
    print(f"  wrote {out_path.name} ({chars // 1024} KB, {len(toc)} headings)")
    return out_path, toc, chars


def build_readme(section_meta: list[dict], images: list[tuple[int, str, Path]]) -> None:
    lines = [
        "# Manual del Jugador 2024 (D&D) — Markdown",
        "",
        "Conversión automática desde el PDF oficial en español (*DND ONE — Manual del Jugador 2024*).",
        "",
        "## Notas",
        "",
        "- El texto se extrajo con `pdftotext` (modo layout) y se reestructuró a Markdown.",
        "- Las **tablas** se detectaron de forma heurística (columnas alineadas por espacios); revisa las críticas en juego.",
        "- Solo se exportaron **imágenes clave** (portada y aperturas de capítulo/apéndice) para no inflar el directorio.",
        "- Numeración: el PDF tiene portada; **página impresa ≈ página PDF − 2**.",
        "- Esta conversión es para uso personal / consulta; respeta los derechos de Wizards of the Coast.",
        "",
        "## Índice general",
        "",
    ]
    for s in section_meta:
        lines.append(
            f"- [{s['title']}]({s['file']}) — PDF p. {s['start']}–{s['end']} "
            f"(~{s['size_kb']} KB)"
        )
        # nested major headings (cap only level 1-ish, limited)
        shown = 0
        for e in s.get("toc", []):
            if e["level"] == 1 and e["title"].upper() not in s["title"].upper():
                lines.append(f"  - [{e['title']}]({s['file']}#{e['anchor']})")
                shown += 1
                if shown >= 12:
                    break
    lines += [
        "",
        "## Imágenes incluidas",
        "",
    ]
    if images:
        lines.append("| Página PDF | Descripción | Archivo |")
        lines.append("| --- | --- | --- |")
        for p, name, path in images:
            rel = os.path.relpath(path, OUT)
            lines.append(f"| {p} | {name} | ![]({rel}) `{rel}` |")
    else:
        lines.append("_No se extrajeron imágenes._")

    lines += [
        "",
        "## Estructura de archivos",
        "",
        "```",
        "Manual_Jugador_2024_MD/",
        "├── README.md                 # este índice",
        "├── 00-….md … 13-….md         # secciones",
        "└── imagenes/                 # arte clave",
        "```",
        "",
        "## Cómo regenerar",
        "",
        "```bash",
        "python3 /home/seba/Documents/convert_dnd_md.py",
        "```",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print("README.md written")


def main() -> int:
    print("PDF:", PDF)
    print("OUT:", OUT)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    img_dir = OUT / "imagenes"

    print("Extracting key images…")
    images = extract_key_images(img_dir)
    images_by_page: dict[int, list[Path]] = defaultdict(list)
    for p, name, path in images:
        images_by_page[p].append(path)

    section_meta = []
    total = 0
    for slug, title, start, end in SECTIONS:
        path, toc, size = write_section(slug, title, start, end, images_by_page)
        total += size
        section_meta.append(
            {
                "title": title,
                "file": path.name,
                "start": start,
                "end": end,
                "size_kb": size // 1024,
                "toc": toc,
            }
        )

    build_readme(section_meta, images)
    print(f"DONE. Total markdown ~{total // 1024} KB in {OUT}")
    # quick tree
    run(["bash", "-lc", f"find '{OUT}' -type f | sort | sed 's|^{OUT}/||'"])
    files = sorted(OUT.rglob("*"))
    for f in files:
        if f.is_file():
            print(f"  {f.relative_to(OUT)} ({f.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
