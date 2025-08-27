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
        _SRC = "x = int(input())\n\nseq = list(map(int, input().split(' ')))\n\nif seq == [0]:\n    print(\"YES\")\n    print(0)\n\nelif seq == [0, 0]:\n    print(\"NO\")\n\nelif seq == [1, 0]:\n    print(\"YES\")\n    print('1->0')\n\nelif seq == [0, 0, 0]:\n    print(\"YES\")\n    print(\"(0->0)->0\")\n\nelif seq == [1, 0, 0]:\n    print(\"NO\")\n\nelif seq[x-1] == 1:\n    print(\"NO\")\n\n#ENDS IN 1\n    \nelif seq[x-2] == 1:\n    print(\"YES\")\n\n    print('->'.join([str(x) for x in seq]))\n\n\n#ENDS IN 10\n\nelif seq == [1] * (x-2) + [0, 0]:\n    print(\"NO\")\n\n#000 BELOW\nelif seq[x-3] == 0:\n    a = ('->'.join([str(x) for x in seq][0:x-3]))\n    print(\"YES\")\n\n    print(a + '->(0->0)->0')\n\n#100\nelse:\n    last = 0\n    for i in range(x-1):\n        if seq[i] == 0 and seq[i+1] == 1:\n            last = i\n    seq[last] = '(0'\n    seq[last+1] = '(1'\n    seq[x-2] = '0))'\n    print(\"YES\")\n    print('->'.join([str(x) for x in seq]))\n"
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
