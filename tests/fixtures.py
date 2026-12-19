"""Synthetic metadata inputs shared by native and Python checks."""


def valid_skill(name='ansible', newline=b'\n'):
    return ('---\nname: ' + name + '\ndescription: "Synthetic description with café"\n---\n\n# Instructions\n').encode().replace(b'\n', newline)


def valid_utf8_skill(name='ansible', newline=b'\n'):
    # Shortest encodings at the two-, three- and four-byte boundaries,
    # including the valid scalars immediately surrounding the surrogate range.
    raw = (valid_skill(name, newline) +
           b'\xc2\x80\xdf\xbf\xe0\xa0\x80\xed\x9f\xbf\xee\x80\x80\xef\xbf\xbf')
    # Cross the usual 16-byte od output boundary with a four-byte sequence.
    padding = b'x' * ((15 - len(raw)) % 16)
    return raw + padding + b'\xf0\x90\x80\x80\xf4\x8f\xbf\xbf'


def malformed_utf8_sequences():
    return {
        'invalid UTF-8 lead': b'\xff',
        'above Unicode maximum': b'\xf4\x90\x80\x80',
        'invalid four-byte lead': b'\xf5\x80\x80\x80',
        'five-byte sequence': b'\xf8\x88\x80\x80\x80',
        'six-byte sequence': b'\xfc\x84\x80\x80\x80\x80',
        'high surrogate': b'\xed\xa0\x80',
        'low surrogate': b'\xed\xbf\xbf',
        'overlong two-byte sequence': b'\xc0\xaf',
        'overlong three-byte sequence': b'\xe0\x9f\xbf',
        'overlong four-byte sequence': b'\xf0\x8f\xbf\xbf',
        'truncated two-byte sequence': b'\xc2',
        'truncated three-byte sequence': b'\xe2\x82',
        'truncated four-byte sequence': b'\xf0\x90\x80',
        'invalid continuation': b'\xe2A\x80',
        'isolated continuation': b'\x80',
        'extra continuation': b'\xc2\xa2\x80',
        'sequence interrupted by newline': b'\xf0\x90\n\x80\x80',
    }


def malformed_skills():
    good = valid_skill()
    return {
        'no delimiters': b'name: ansible\ndescription: "Fixture"\n',
        'no opening': good[4:],
        'no closing': good.replace(b'\n---\n', b'\n', 1),
        'no name': good.replace(b'name: ansible\n', b''),
        'empty name': good.replace(b'name: ansible', b'name: '),
        'invalid name': good.replace(b'name: ansible', b'name: ../ansible'),
        'wrong name': good.replace(b'name: ansible', b'name: proxmox'),
        'no description': b'---\nname: ansible\n---\nBody\n',
        'empty description': b'---\nname: ansible\ndescription: ""\n---\nBody\n',
        'blank description': b'---\nname: ansible\ndescription: "   "\n---\nBody\n',
        'unicode blank description': '---\nname: ansible\ndescription: "\u00a0"\n---\nBody\n'.encode(),
        'duplicate name': good.replace(b'name: ansible\n', b'name: ansible\nname: ansible\n'),
        'duplicate description': good.replace(b'\n---\n', b'\ndescription: "Duplicate"\n---\n'),
        'unquoted description': good.replace(b'"', b''),
        'unterminated quote': good.replace(b'"', b'', 1),
        'escaped description': good.replace(b'Synthetic', b'Synthetic\\n'),
        'extra field': good.replace(b'\n---\n', b'\nother: value\n---\n'),
        'reordered fields': b'---\ndescription: "Fixture"\nname: ansible\n---\nBody\n',
        'empty body': good.split(b'\n---\n')[0] + b'\n---\n',
        'no body': good.split(b'\n---\n')[0] + b'\n---',
        'blank body': good.replace(b'# Instructions', b' \t\n'),
        'unicode blank body': good.replace(b'# Instructions', '\u2003\u00a0'.encode()),
        **{label: good + raw for label, raw in malformed_utf8_sequences().items()},
        'BOM': b'\xef\xbb\xbf' + good,
        'bare CR': good.replace(b'\n', b'\r', 1),
        'trailing bare CR': good + b'\r',
        'NUL': good + b'\0',
        'DEL description': good.replace(b'Synthetic', b'Synthetic\x7f'),
        'Unicode control description': good.replace(b'Synthetic', 'Synthetic\u0081'.encode()),
        'Unicode line separator description': good.replace(b'Synthetic', 'Synthetic\u2028'.encode()),
    }
