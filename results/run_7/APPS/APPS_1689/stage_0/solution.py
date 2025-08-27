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
        _SRC = "#!/usr/bin/env python3\n\ndef main():\n    try:\n        while True:\n            n = int(input())\n            grid = [input() for i in range(n)]\n            for i, row in enumerate(grid):\n                if row[:2] == \"OO\":\n                    grid[i] = \"++\" + row[2:]\n                    break\n                elif row[-2:] == \"OO\":\n                    grid[i] = row[:-2] + \"++\"\n                    break\n            else:\n                print(\"NO\")\n                continue\n\n            print(\"YES\")\n            print('\\n'.join(grid))\n\n    except EOFError:\n        pass\n\nmain()\n"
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
