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
        _SRC = "A = input()\nB = input()\nC = input()\nturn = 'a'\nwhile True:\n  if turn == 'a':\n    if len(A) == 0:\n      print('A')\n      break\n    turn = A[0]\n    A = A[1:]\n  elif turn == 'b':\n    if len(B) == 0:\n      print('B')\n      break\n    turn = B[0]\n    B = B[1:]\n  else:\n    if len(C) == 0:\n      print('C')\n      break\n    turn = C[0]\n    C = C[1:]"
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
