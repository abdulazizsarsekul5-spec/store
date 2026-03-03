"""Compile .po files to .mo without external gettext tools."""

from __future__ import annotations

import ast
import struct
from pathlib import Path


def _unquote(value: str) -> str:
    return ast.literal_eval(value)


def read_po(po_path: Path) -> dict[str, str]:
    messages: dict[str, str] = {}
    msgid_parts: list[str] = []
    msgstr_parts: list[str] = []
    mode: str | None = None

    def flush() -> None:
        nonlocal msgid_parts, msgstr_parts, mode
        if not msgid_parts:
            return
        msgid = "".join(msgid_parts)
        msgstr = "".join(msgstr_parts)
        messages[msgid] = msgstr
        msgid_parts = []
        msgstr_parts = []
        mode = None

    for raw_line in po_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()

        if not line:
            flush()
            continue

        if line.startswith("#"):
            continue

        if line.startswith("msgid "):
            flush()
            mode = "msgid"
            msgid_parts.append(_unquote(line[6:].strip()))
            continue

        if line.startswith("msgstr "):
            mode = "msgstr"
            msgstr_parts.append(_unquote(line[7:].strip()))
            continue

        if line.startswith('"') and line.endswith('"'):
            if mode == "msgid":
                msgid_parts.append(_unquote(line))
            elif mode == "msgstr":
                msgstr_parts.append(_unquote(line))
            continue

    flush()
    return messages


def write_mo(messages: dict[str, str], mo_path: Path) -> None:
    items = sorted(messages.items(), key=lambda pair: pair[0])
    ids = [msgid.encode("utf-8") for msgid, _ in items]
    strs = [msgstr.encode("utf-8") for _, msgstr in items]

    n = len(items)
    keystart = 7 * 4
    id_offset = keystart
    str_offset = id_offset + n * 8

    current_offset = str_offset + n * 8
    id_table: list[tuple[int, int]] = []
    id_data = bytearray()

    for value in ids:
        id_table.append((len(value), current_offset))
        id_data.extend(value + b"\x00")
        current_offset += len(value) + 1

    str_table: list[tuple[int, int]] = []
    str_data = bytearray()

    for value in strs:
        str_table.append((len(value), current_offset))
        str_data.extend(value + b"\x00")
        current_offset += len(value) + 1

    output = bytearray()
    output.extend(
        struct.pack(
            "Iiiiiii",
            0x950412DE,
            0,
            n,
            id_offset,
            str_offset,
            0,
            0,
        )
    )

    for length, offset in id_table:
        output.extend(struct.pack("II", length, offset))

    for length, offset in str_table:
        output.extend(struct.pack("II", length, offset))

    output.extend(id_data)
    output.extend(str_data)

    mo_path.parent.mkdir(parents=True, exist_ok=True)
    mo_path.write_bytes(bytes(output))


def compile_po(po_path: Path) -> Path:
    messages = read_po(po_path)
    mo_path = po_path.with_suffix(".mo")
    write_mo(messages, mo_path)
    return mo_path


def main() -> None:
    locale_root = Path("locale")
    po_files = sorted(locale_root.glob("*/LC_MESSAGES/django.po"))
    if not po_files:
        print("No django.po files found in locale/*/LC_MESSAGES")
        return

    for po_file in po_files:
        mo_file = compile_po(po_file)
        print(f"Compiled: {po_file} -> {mo_file}")


if __name__ == "__main__":
    main()
