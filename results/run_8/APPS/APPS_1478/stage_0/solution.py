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
        _SRC = "import sys\n\n\ns = sys.stdin.readline().strip().split(\",\")\nn = len(s) // 2\nlevels = [[]]\nstack = []\nfor i in range(n):\n    st = s[i * 2]\n    if (len(stack) + 1 > len(levels)):\n        levels.append([])\n    levels[len(stack)].append(st)\n    if (len(stack)):\n        stack[-1] -= 1\n    nm = int(s[i * 2 + 1])\n    stack.append(nm)\n    while (len(stack) and stack[-1] == 0):\n        stack.pop()\nsys.stdout.write(\"{}\\n\".format(len(levels)) + '\\n'.join([' '.join(x) for x in levels]) + '\\n')\nsys.stdout.flush()\n\n\n\n\n"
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
