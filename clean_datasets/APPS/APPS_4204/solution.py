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
        _SRC = "S = input()\nK = int(input())\n\nif len(S) == 1:\n    print(S)\nelse:\n    flg = False\n    while S[0] == '1':\n        S = S[1:]\n        K -= 1\n\n        if K == 0:\n            print(1)\n            flg = True\n            break\n    \n    if not flg:\n        if S[0] == '2':\n            if K.bit_length() - 1 >= 5000000000000000:\n                print(S[1])\n            else:\n                print(S[0])\n        else:\n            print(S[0])"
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
