# Generated value check: what daffodil read, held to what the model reads

import hashlib
import json
import math
import re
import os
import xml.etree.ElementTree as ElementTree

# the value of a field holding none, as the model lists it
MARKER = "(null)"
NIL = "{http://www.w3.org/2001/XMLSchema-instance}nil"


def load(directory, name):
    """A json file the generator wrote, or None where it wrote none."""
    path = os.path.join(directory, name)

    if not os.path.exists(path):
        return None

    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def expected(values, payload):
    """The model's values of a payload, looked up by its bytes; None where it has none."""
    if values is None:
        return None

    return values.get(hashlib.sha256(payload).hexdigest())


def compare(map, root, listed, infoset):
    """The differences between what daffodil read and what the model lists, at most a few of each."""
    tree = map[root]
    indexed = prefixes(listed)
    read = {}
    walk(ElementTree.fromstring(infoset), tree["root"], tree["root"], tree["elements"], indexed, read)

    problems = []

    for path, (value, kind) in read.items():
        if path not in listed:
            problems.append(f"{path} = {value!r} is not a value the model reads")
        elif not same(value, listed[path], kind):
            problems.append(f"{path} = {value!r}, the model reads {listed[path]!r}")

    for path, value in listed.items():
        if path not in read and not structural(tree["elements"], path, value):
            problems.append(f"{path}: the model reads {value!r}, daffodil read nothing there")

    return problems


def structural(elements, path, value):
    """Is the model's value one of structure, which no infoset element holds: a group's composite value,
    or the arm a branch took where that arm has no members to print?"""
    entry = elements.get(re.sub(r"\[\d+\]", "", path))

    if entry is None or "children" not in entry:
        return False

    if not entry.get("branch"):
        return True

    return value in elements and not elements[value].get("children", True)


def prefixes(listed):
    """The paths the model indexes the entries of - every path written in front of a [ - and how many entries each holds."""
    result = {}

    for path in listed:
        for match in re.finditer(r"\[(\d+)\]", path):
            prefix = path[:match.start()]
            result[prefix] = max(result.get(prefix, 0), int(match.group(1)) + 1)

    return result


def walk(node, address, path, elements, indexed, read, occurrence=0):
    """The values an infoset element holds, named by the model's addresses."""
    entry = elements[address]

    if "children" not in entry:
        if entry["read"] != "none":
            read[path] = (MARKER, "text") if node.get(NIL) == "true" else canonical(entry, node.text or "")
        return

    names = {child.tag.rsplit("}", 1)[-1] for child in node}
    kids = entry["children"]

    # a level the schema leaves out - a branch whose arms it writes inline, a group it reads as its
    # members - is named by none of the infoset's members: they are the members of one member the model
    # gives the element, the one they name most of
    if names and not names & set(kids):
        inline = [(len(names & set(elements[kid]["children"])), kid) for kid in kids.values() if "children" in elements[kid]]
        overlap, only = max(inline, default=(0, None))

        if overlap:
            if entry.get("branch"):
                read[path] = (only, "text")

            step = path + "." + only[len(address) + 1:]
            step = f"{step}[{occurrence}]" if step in indexed else step

            walk(node, only, step, elements, indexed, read)
            return

    if entry.get("branch"):
        taken = [kids[name] for name in (child.tag.rsplit("}", 1)[-1] for child in node) if name in kids]

        if taken:
            read[path] = (taken[0], "text")

            # a selector every arm leads with is read once, ahead of the arms, and is the taken arm's own
            for child in node:
                name = child.tag.rsplit("}", 1)[-1]

                if name not in kids and len(child) == 0:
                    found = leading(elements, taken[0], path + "." + taken[0][len(address) + 1:], name)

                    if found is not None:
                        walk(child, found[0], found[1], elements, indexed, read)

    members(node, address, path, elements, indexed, read, {})


def leading(elements, address, path, name):
    """The field an element leads with, by the name the schema gives it: its first member, or what that leads with."""
    for member_name, member in elements[address].get("children", {}).items():
        step = path + "." + member[len(address) + 1:]

        if member_name == name and "children" not in elements[member]:
            return member, step
        if "children" in elements[member]:
            return leading(elements, member, step, name)

        return None

    return None


def members(node, address, path, elements, indexed, read, counts):
    """The members of an infoset element, each entry of a run indexed as the model indexes it."""
    entry = elements[address]

    for child in node:
        name = child.tag.rsplit("}", 1)[-1]
        member = entry["children"].get(name)

        # an element the model does not name is the schema's own: a value daffodil computes, which
        # holds nothing the model lists, or a level it adds, which holds the model's members
        if member is None:
            members(child, address, path, elements, indexed, read, counts)
            continue

        occurrence = counts.get(name, 0)
        counts[name] = occurrence + 1

        step = path + "." + member[len(address) + 1:]

        # a run of slots holds as many entries as the model lists; the slots past them hold none
        if elements[member].get("slots") and occurrence >= indexed.get(step, 0):
            continue

        step = f"{step}[{occurrence}]" if step in indexed else step

        walk(child, member, step, elements, indexed, read, occurrence)


def canonical(reading, printed):
    """What daffodil printed for a field, written as the model writes its value, and how to compare it."""
    read = reading["read"]

    if read == "real":
        return printed, "real"

    if read in ("integer", "scaled"):
        value = number(reading, printed)

        # daffodil cannot read a binary number as nil: the sentinel's bits are the model's null
        if "nil" in reading and str(value % (1 << 8 * reading["width"])) == reading["nil"]:
            return MARKER, "text"
        if absent(reading, held(reading, value)):
            return MARKER, "text"

        return (str(value) if read == "integer" else scaled(value, reading["scale"])), "text"

    raw = wire(reading, printed)

    if absent(reading, raw):
        return MARKER, "text"

    if read == "bytes":
        return (MARKER if raw.hex() == reading.get("nilbytes") else raw.hex()), "text"

    text = raw.decode("latin-1")

    if read == "numeric":
        return numeric(text, reading["radix"]), "text"
    if read == "inline":
        return inline(text, reading["codes"]), "text"

    return filled(text, reading["fill"], reading["justified"]), "text"


def absent(reading, raw):
    """Do the bytes hold no value, as the model asks it of a field nullable by its first byte or a fill?"""
    if "nullfirst" in reading:
        return raw[:1] == bytes([reading["nullfirst"]])
    if "nullfill" in reading:
        return len(raw) > 0 and all(byte == reading["nullfill"] for byte in raw)

    return False


def held(reading, value):
    """The bytes a number was read from, laid back in the field's width and order."""
    try:
        return value.to_bytes(reading["width"], "little" if reading["little"] else "big", signed=reading["signed"])
    except OverflowError:
        return b""


def wire(reading, printed):
    """The bytes daffodil read, from what it printed: hex as itself, text encoded back in the codec it was decoded in."""
    if reading["printed"] == "hex":
        return bytes.fromhex(printed)

    # daffodil writes a character xml cannot hold as the private use character 0xE000 above it
    text = "".join(chr(ord(c) - 0xE000) if 0xE000 <= ord(c) <= 0xE0FF else c for c in printed)

    try:
        raw = text.encode(reading["codec"])
    except UnicodeError:
        # a character the codec has no byte for is one daffodil replaced on decoding: the byte is lost
        raw = text.encode("utf-8")

    # a pad the schema trims is bytes daffodil read but did not print
    if "pad" in reading:
        raw = raw.ljust(reading["width"], bytes([reading["pad"]]))

    return raw


def number(reading, printed):
    """The integer a field holds, from its decimal digits or the hex of its bytes."""
    if reading["printed"] == "hex":
        return int.from_bytes(bytes.fromhex(printed), "little" if reading["little"] else "big", signed=reading["signed"])

    return int(printed.strip())


def scaled(mantissa, scale):
    """An integer scaled by a power of ten, written exactly: no zeros after the last digit that counts."""
    negative = mantissa < 0
    digits = str(abs(mantissa))

    if scale >= 0:
        return ("-" if negative else "") + digits + ("" if mantissa == 0 else "0" * scale)

    places = -scale
    digits = digits.rjust(places + 1, "0")
    whole = digits[:-places]
    fraction = digits[-places:].rstrip("0")
    text = whole if not fraction else f"{whole}.{fraction}"

    return "-" + text if negative and text != "0" else text


def numeric(text, radix):
    """The number text spells, without the zeros or spaces in front of it; blank text spells none."""
    digits = text.strip(" \0")

    if not digits:
        return MARKER

    try:
        return str(int(digits, int(radix)))
    except ValueError:
        return text


def inline(text, codes):
    """A number whose last character may be a code raising it by a power of ten."""
    written = text.strip(" \0")

    if not written or written[-1].isdigit() or written[-1] not in codes:
        return numeric(text, "10")

    digits = numeric(written[:-1], "10")

    return scaled(int(digits), codes[written[-1]]) if digits.lstrip("-").isdigit() else text


def filled(text, fill, justified):
    """Text with the fill it names taken off the side its justification leaves open."""
    if fill is None:
        return text
    if justified == "Right":
        return text.lstrip(fill)
    if justified == "Centered":
        return text.strip(fill)

    return text.rstrip(fill)


def same(value, listed, kind):
    """Is what daffodil read the model's value? A real number is compared as the number it is."""
    if kind != "real":
        return value == listed

    try:
        a, b = float(value), float(listed)
    except ValueError:
        return value == listed

    return a == b or (math.isnan(a) and math.isnan(b))
