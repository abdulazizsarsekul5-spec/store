import ast
import struct
from pathlib import Path


def _unescape(po_string: str) -> str:
    return ast.literal_eval(po_string)


def parse_po(path: Path) -> dict[str, str]:
    entries: dict[str, str] = {}
    msgid = None
    msgid_plural = None
    msgstrs: dict[int, str] = {}
    section = None
    current_index = 0

    def finalize() -> None:
        nonlocal msgid, msgid_plural, msgstrs, section, current_index
        if msgid is None:
            return

        if msgid_plural is not None:
            max_index = max(msgstrs.keys(), default=0)
            parts = [msgstrs.get(i, "") for i in range(max_index + 1)]
            entries[f"{msgid}\x00{msgid_plural}"] = "\x00".join(parts)
        else:
            entries[msgid] = msgstrs.get(0, "")

        msgid = None
        msgid_plural = None
        msgstrs = {}
        section = None
        current_index = 0

    lines = path.read_text(encoding="utf-8").splitlines()
    if lines and lines[0].startswith("\ufeff"):
        lines[0] = lines[0].lstrip("\ufeff")

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            finalize()
            continue
        if line.startswith("#"):
            continue
        if line.startswith("msgid "):
            finalize()
            section = "msgid"
            msgid = _unescape(line[5:].strip())
            continue
        if line.startswith("msgid_plural "):
            section = "msgid_plural"
            msgid_plural = _unescape(line[len("msgid_plural ") :].strip())
            continue
        if line.startswith("msgstr["):
            section = "msgstr_plural"
            idx_end = line.find("]")
            current_index = int(line[7:idx_end])
            msgstrs[current_index] = _unescape(line[idx_end + 1 :].strip())
            continue
        if line.startswith("msgstr "):
            section = "msgstr"
            current_index = 0
            msgstrs[current_index] = _unescape(line[6:].strip())
            continue
        if line.startswith("\""):
            text = _unescape(line)
            if section == "msgid":
                msgid = (msgid or "") + text
            elif section == "msgid_plural":
                msgid_plural = (msgid_plural or "") + text
            elif section == "msgstr":
                msgstrs[current_index] = msgstrs.get(current_index, "") + text
            elif section == "msgstr_plural":
                msgstrs[current_index] = msgstrs.get(current_index, "") + text

    finalize()
    return entries


def write_mo(entries: dict[str, str], path: Path) -> None:
    keys = sorted(entries.keys())
    ids = b""
    strs = b""
    id_offsets = []
    str_offsets = []

    pos = 0
    for key in keys:
        raw = key.encode("utf-8")
        id_offsets.append((len(raw), pos))
        ids += raw + b"\x00"
        pos += len(raw) + 1

    pos = 0
    for key in keys:
        raw = entries[key].encode("utf-8")
        str_offsets.append((len(raw), pos))
        strs += raw + b"\x00"
        pos += len(raw) + 1

    num = len(keys)
    header_size = 7 * 4
    offset_ids = header_size
    offset_strs = offset_ids + num * 8
    offset_msgids = offset_strs + num * 8
    offset_msgstrs = offset_msgids + len(ids)

    output = []
    output.append(struct.pack("<7I", 0x950412DE, 0, num, offset_ids, offset_strs, 0, 0))

    for length, off in id_offsets:
        output.append(struct.pack("<2I", length, offset_msgids + off))
    for length, off in str_offsets:
        output.append(struct.pack("<2I", length, offset_msgstrs + off))

    output.append(ids)
    output.append(strs)
    path.write_bytes(b"".join(output))


def main() -> None:
    base = Path(__file__).resolve().parent.parent / "locale"
    for po_path in base.glob("*/LC_MESSAGES/django.po"):
        entries = parse_po(po_path)
        mo_path = po_path.with_suffix(".mo")
        write_mo(entries, mo_path)


if __name__ == "__main__":
    main()
