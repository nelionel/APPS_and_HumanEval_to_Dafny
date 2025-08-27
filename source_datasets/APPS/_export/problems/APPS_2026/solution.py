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
        _SRC = "n = int(input())\na = input()\nprot = dict()\nprot[\"D\"] = \"U\"\nprot[\"L\"] = \"R\"\nprot[\"R\"] = \"L\"\nprot[\"U\"] = \"D\"\nwas = set()\nans = 1\nfor i in range(n):\n    if (a[i] not in was):\n        if (len(was) == 0):\n            was.add(a[i])\n        elif len(was) == 1:\n            if (prot[a[i]] not in was):\n                was.add(a[i])\n            else:\n                was.clear()\n                was.add(a[i])\n                ans += 1\n        else:\n            was.clear()\n            was.add(a[i])\n            ans += 1\nprint(ans)"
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
