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
        _SRC = "s = input()\nL = []\n\nfor i in s:\n L.append(i)\n\nvowels = ['A', 'E', 'I', 'O', 'U']\n\nflag = 0\nfor i in range(len(L)-2):\n if (L[i] in vowels) and (L[i+1] in vowels) and (L[i+2] in vowels):\n  flag = 1\n  break\nif flag == 1:\n while 'A' in L:\n  L.remove('A')\n\n while 'E' in L:\n  L.remove('E')\n\n while 'I' in L:\n  L.remove('I')\n\n while 'O' in L:\n  L.remove('O')\n\n while 'U' in L:\n  L.remove('U')\n\n newL = []\n\n for i in L:\n  if i not in newL:\n   newL.append(i)\n\n if len(newL) >= 5:\n  print(\"GOOD\")\n else:\n  print(-1)\nelse:\n print(-1)"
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
