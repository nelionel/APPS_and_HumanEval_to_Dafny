import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "\"\"\"\nCodeforces Good Bye 2016 Contest Problem B\n\nAuthor  : chaotic_iak\nLanguage: Python 3.5.2\n\"\"\"\n\n################################################### SOLUTION\n\ndef main():\n    latitude = 0\n    n, = read()\n    for i in range(n):\n        l, d = read(str)\n        l = int(l)\n        if latitude == 0:\n            if d != \"South\":\n                return \"NO\"\n        if latitude == 20000:\n            if d != \"North\":\n                return \"NO\"\n        if d == \"South\":\n            latitude += l\n        elif d == \"North\":\n            latitude -= l\n        if not (0 <= latitude <= 20000):\n            return \"NO\"\n    if latitude != 0:\n        return \"NO\"\n    return \"YES\"\n\n#################################################### HELPERS\n\ndef read(callback=int):\n    return list(map(callback, input().strip().split()))\n\ndef write(value, end=\"\\n\"):\n    if value is None: return\n    try:\n        if not isinstance(value, str):\n            value = \" \".join(map(str, value))\n    except:\n        pass\n    print(value, end=end)\n\nwrite(main())\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
