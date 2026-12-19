"""Synthetic metadata inputs shared by native and Python checks."""


def valid_skill(name='ansible', newline=b'\n'):
    return ('---\nname: ' + name + '\ndescription: "Synthetic description with café"\n---\n\n# Instructions\n').encode().replace(b'\n', newline)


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
        'invalid UTF-8': good + b'\xff',
        'BOM': b'\xef\xbb\xbf' + good,
        'bare CR': good.replace(b'\n', b'\r', 1),
        'trailing bare CR': good + b'\r',
        'NUL': good + b'\0',
        'DEL description': good.replace(b'Synthetic', b'Synthetic\x7f'),
        'Unicode control description': good.replace(b'Synthetic', 'Synthetic\u0081'.encode()),
        'Unicode line separator description': good.replace(b'Synthetic', 'Synthetic\u2028'.encode()),
    }
