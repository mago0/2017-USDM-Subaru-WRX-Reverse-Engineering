"""Output path policy and writers for the image and its reports."""
from __future__ import annotations

import json
from pathlib import Path

from . import image as im
from .pipeline import LABEL, Result

LABEL_TOKEN = "NOT_VALIDATED_FOR_FLASHING"
REPO_ROOT = Path(__file__).resolve().parents[4]
DEFAULT_STOCK = REPO_ROOT / im.STOCK_FILENAME
DEFAULT_TABLE_MAP = REPO_ROOT / "Findings" / "LF79103P" / "LF79103P_table_map.csv"
DEFAULT_S0_VERDICTS = REPO_ROOT / "Findings" / "LF79103P" / "data" / "s0_verdicts.csv"
BUILD_DIR = REPO_ROOT / "build"


def labelled(path: Path) -> Path:
    """Add the NOT_VALIDATED_FOR_FLASHING token to the file name when it is missing."""
    if LABEL_TOKEN in path.name:
        return path
    return path.with_name(f"{path.stem}.{LABEL_TOKEN}{path.suffix or '.bin'}")


def check_output_path(path: Path, stock_path: Path, force: bool = False,
                      repo_root: Path = REPO_ROOT) -> Path:
    """Output must be under <repo>/build/ or outside the repo, never the stock file."""
    p = labelled(Path(path)).resolve()
    root = repo_root.resolve()
    if p == Path(stock_path).resolve():
        raise im.PipelineAbort("output path is the stock image")
    if p.is_relative_to(root) and not p.is_relative_to(root / "build"):
        raise im.PipelineAbort("output inside the repo must be under build/ (untracked)")
    for side in (p, _side(p, ".report.json"), _side(p, ".report.md")):
        if side.exists() and not force:
            raise im.PipelineAbort(f"{display(side)} exists; pass --force to overwrite")
    return p


def _side(p: Path, suffix: str) -> Path:
    return p.with_name(p.name + suffix)


def display(p: Path, repo_root: Path = REPO_ROOT) -> str:
    """Repo-relative path when inside the repo, else the bare file name (no local paths)."""
    p = Path(p).resolve()
    try:
        return p.relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        return p.name


def _g(v) -> str:
    return "undefined" if v is None else f"{v:.6g}"


def render_markdown(rep: dict) -> str:
    c = rep["checksum"]
    lines = [
        f"# Write pipeline report - **{LABEL}**", "",
        f"- Tool: {rep['tool']}; edit list: {rep['description'] or '(no description)'}",
        f"- Stock: `{rep['stock']['file']}` sha256 `{rep['stock']['sha256']}`",
        f"- Output: `{rep['output']['file']}` sha256 `{rep['output']['sha256']}`",
        f"- Identical to stock: {rep['identical_to_stock']}; changed bytes: {rep['changed_bytes']}",
        f"- Checksum: correction word {c['correction_addr']} {c['stock_word']} -> {c['new_word']}; "
        f"sum {c['stock_sum']} -> {c['output_sum']}",
        "- Markers (output): " + ", ".join(f"{k}={'ok' if v['ok'] else 'FAIL'}"
                                           for k, v in rep["markers"]["output"].items()),
        f"- Resolver: {rep['resolver']['name']} (policy {rep['resolver']['policy']})",
        (f"- CVN (mode 09, ECU-computed, not stored): {rep['cvn']['stock']['cvn']} -> {rep['cvn']['output']['cvn']}; "
         f"CRC-16 {rep['cvn']['stock']['crc16']} -> {rep['cvn']['output']['crc16']}" if "cvn" in rep else
         "- CVN: not computed"),
        "- Validation: " + "; ".join(f"{k}: {v}" for k, v in rep["validation"].items()),
        ("- Keep-stock cells (FLASH_DANGER_RANKING.md 2.1): "
         + ("not enforced" if not rep.get("keep_stock", {}).get("enforced") else
            "enforced; overrides used: " + (", ".join(f"{o['address']} ({o['table']}: {o['old']} -> {o['new']})"
                                                     for o in rep["keep_stock"]["overrides_used"]) or "none"))),
        "", "## Changed ranges", "",
        "| start | end | old | new | owners |", "|---|---|---|---|---|",
    ]
    for r in rep["changed_ranges"]:
        lines.append(f"| {r['start']} | {r['end']} | `{r['old']}` | `{r['new']}` | {'; '.join(r['owners'])} |")
    for e in rep["edits"]:
        lines += ["", f"## Edit {e['n']}: {e['table']}", "",
                  f"{e['type']} {e['storagetype']} @ {e['address']} range {e['range'][0]}-{e['range'][1]}, "
                  f"scale `{e['scaling_expression']}` ({e['units']}), resolver {e['resolver']['status']}"
                  + (f" ({e['resolver']['decoders']})" if e['resolver'].get('decoders') else "")
                  + f", policy {e.get('policy_applied', '')}", ""]
        if e.get("evidence_note"):
            lines += [f"> **Note:** {e['evidence_note']}", ""]
        if e.get("shared_axis_note"):
            lines += [f"> **Note:** {e['shared_axis_note']}", ""]
        if e.get("undocumented_reader_note"):
            lines += [f"> **Note:** {e['undocumented_reader_note']}", ""]
        lines += ["| cell | addr | old raw | new raw | old eng | new eng | rounding err |",
                  "|---|---|---|---|---|---|---|"]
        for cl in e["cells"]:
            lines.append(f"| {cl['index']} | {cl['address']} | {cl['old_raw']} | {cl['new_raw']} | "
                         f"{_g(cl['old_eng'])} | {_g(cl['new_eng'])} | {cl['rounding_error_eng']:.3g} |")
    lines += ["", f"**{LABEL}.**", ""]
    return "\n".join(lines)


def write_outputs(res: Result, out_path: Path, stock_path: Path) -> dict:
    """Write image + reports at an already-checked path, then re-check the stock file hash."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rep = res.report
    rep["output"]["file"] = display(out_path)
    out_path.write_bytes(res.output)
    if im.sha256(out_path.read_bytes()) != rep["output"]["sha256"]:
        raise im.PipelineAbort("output read-back hash mismatch")
    _side(out_path, ".report.json").write_text(json.dumps(rep, indent=2) + "\n")
    _side(out_path, ".report.md").write_text(render_markdown(rep))
    if im.sha256(Path(stock_path).read_bytes()) != im.STOCK_SHA256:
        raise im.PipelineAbort("STOCK IMAGE HASH CHANGED - investigate immediately")
    return {"image": display(out_path), "report_json": display(_side(out_path, ".report.json")),
            "report_md": display(_side(out_path, ".report.md"))}
