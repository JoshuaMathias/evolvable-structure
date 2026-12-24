"""The text of a document for ``esoi import``, or a plain reason why it can't be read and how to convert it. A file is never stored as bytes nobody can read.

Read here: text in any encoding a person's editor writes (UTF-8, UTF-16 with its mark, Windows-1252) and Word's .docx, whose headings, lists and tables come out as the Markdown
``import_material`` divides (``# ``, ``- ``, ``| a | b |``). Everything else is refused. Standard library only.
"""
from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path
from typing import Iterator, List, Tuple
from xml.etree import ElementTree

LIMIT = 50_000_000   # bytes: far beyond any document people wrote; what is larger is data
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"   # a second copy of a text box, for old programs
BESIDE = {"word/footnotes.xml": "footnotes", "word/endnotes.xml": "endnotes", "word/comments.xml": "comments"}
SAVE_AS_TEXT = "open it and save or export it as plain text (.txt, UTF-8), then import that file"


class Unreadable(ValueError):
    """The document can't be read as text; the message says what to do."""


def pdf_steps(name: str) -> str:
    stem = Path(name).stem
    return (f"{name} is a PDF, which esoi can't read. Convert it first: `pdftotext -layout \"{name}\" \"{stem}.txt\"` (from the free poppler tools), or open it, select all and paste the text into a .txt file. "
            f"A scanned PDF needs text recognition (OCR) before either. Then import {stem}.txt, and look through it for what the conversion lost")


def words_of(element) -> str:
    """The text of one Word paragraph, with its tabs and line breaks; deleted text (a tracked change) is not in it."""
    out: List[str] = []

    def walk(node) -> None:
        for child in node:
            if child.tag in (FALLBACK, WORD + "del", WORD + "moveFrom"):
                continue
            if child.tag == WORD + "t":
                out.append(child.text or "")
            elif child.tag in (WORD + "tab", WORD + "br", WORD + "cr"):
                out.append(" ")
            elif child.tag == WORD + "noBreakHyphen":
                out.append("-")
            else:
                if child.tag == WORD + "p" and out:   # a paragraph inside a text box
                    out.append(" ")
                walk(child)
    walk(element)
    return " ".join("".join(out).split())


def blocks_of(body) -> Iterator[str]:
    """The blocks of a Word document in order: a heading as ``# text``, a list paragraph as ``- text``, a table as Markdown rows, anything else as it is."""
    for node in body:
        if node.tag == WORD + "p":
            text = words_of(node)
            if not text:
                continue
            style = node.find(f"{WORD}pPr/{WORD}pStyle")
            named = (style.get(WORD + "val") or "") if style is not None else ""
            level = re.fullmatch(r"(?i)heading\s*(\d)", named)
            listed = node.find(f"{WORD}pPr/{WORD}numPr") is not None or named.lower().startswith("list")
            yield "#" * int(level.group(1)) + " " + text if level and int(level.group(1)) else f"# {text}" if named.lower() == "title" else f"- {text}" if listed else text
        elif node.tag == WORD + "tbl":
            rows = [[" ".join(filter(None, (words_of(p) for p in cell.iter(WORD + "p")))).replace("|", "\\|") for cell in row.iter(WORD + "tc")] for row in node.iter(WORD + "tr")]
            yield "\n".join("| " + " | ".join(row) + " |" for row in rows if any(row))
        elif node.tag not in (FALLBACK, WORD + "del", WORD + "moveFrom"):
            yield from blocks_of(node)   # a content control, a tracked insertion: what it holds


def docx_text(name: str, archive: zipfile.ZipFile) -> Tuple[str, List[str]]:
    part = archive.getinfo("word/document.xml")
    if part.file_size > 4 * LIMIT:
        raise Unreadable(f"{name} unpacks to more than {4 * LIMIT // 1_000_000} MB of text: {SAVE_AS_TEXT}, in parts")
    data = archive.read(part)
    if b"<!DOCTYPE" in data[:2000]:   # Word never writes one; it could make a small file unfold without end
        raise Unreadable(f"{name} is not a Word document as Word writes it: {SAVE_AS_TEXT}")
    try:
        body = ElementTree.fromstring(data).find(WORD + "body")
    except ElementTree.ParseError as error:
        raise Unreadable(f"{name} is a damaged Word document ({error}): {SAVE_AS_TEXT}")
    text = "\n\n".join(blocks_of(body)) if body is not None else ""
    names = set(archive.namelist())
    beside = [word for path, word in BESIDE.items() if path in names and archive.getinfo(path).file_size < LIMIT and re.search(rb"<w:t[ >][^<]*[^<\s]", archive.read(path))]
    beside += ["headers and footers"] if any(re.fullmatch(r"word/(header|footer)\d*\.xml", n) for n in names) else []
    beside += ["pictures"] if any(n.startswith("word/media/") for n in names) else []
    return text, [f"read the text of a Word document; its {', '.join(beside)} were not read"] if beside else []


def zipped_text(name: str, raw: bytes) -> Tuple[str, List[str]]:
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            if "word/document.xml" in archive.namelist():
                return docx_text(name, archive)
    except (zipfile.BadZipFile, NotImplementedError, RuntimeError, OSError) as error:
        raise Unreadable(f"{name} can't be opened ({error}): {SAVE_AS_TEXT}")
    kind = {".xlsx": "a spreadsheet: save each sheet as .csv", ".ods": "a spreadsheet: save each sheet as .csv", ".zip": "a zip archive: unpack it, then import each document"}.get(Path(name).suffix.lower())
    raise Unreadable(f"{name} is {kind}" + (", then import that file" if "csv" in kind else "") if kind else f"{name} is a packed file esoi can't read: {SAVE_AS_TEXT}")


def read(path: Path) -> Tuple[str, List[str]]:
    """``(text, notes)`` of a document; raises ``Unreadable`` with what to do instead."""
    name, size = path.name, path.stat().st_size
    if size > LIMIT:
        raise Unreadable(f"{name} is larger than {LIMIT // 1_000_000} MB, which no written document is as plain text: {SAVE_AS_TEXT}; when the text itself is that large, "
                         f"cut it into files (`split -b 40m \"{name}\" part-`) and import each")
    raw = path.read_bytes()
    if raw[:1024].lstrip().startswith(b"%PDF"):
        raise Unreadable(pdf_steps(name))
    if raw.startswith(b"PK\x03\x04"):
        return zipped_text(name, raw)
    if raw.startswith(b"\xd0\xcf\x11\xe0"):
        raise Unreadable(f"{name} is an old Office file (.doc, .xls or .ppt): save it as .docx, or {SAVE_AS_TEXT}")
    if raw.startswith(b"{\\rtf") or re.match(rb"\s*(<!doctype html|<html)", raw[:1024], re.I):
        raise Unreadable(f"{name} is {'rich text (RTF)' if raw.startswith(b'{') else 'a web page (HTML)'}, whose marks would be stored with its words: {SAVE_AS_TEXT}")
    notes: List[str] = []
    try:
        text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
    except UnicodeDecodeError:
        try:
            text = raw.decode("cp1252")
            notes.append("it is not UTF-8 and was read as Windows-1252; if letters with accents look wrong, save it as UTF-8 and import that")
        except UnicodeDecodeError:
            text = "\0"
    if "\0" in text or len(re.findall(r"[\x01-\x08\x0e-\x1b]", text)) * 100 > len(text):
        raise Unreadable(f"{name} is not text (a picture, a recording or another program's own format): {SAVE_AS_TEXT}")
    return text, notes
