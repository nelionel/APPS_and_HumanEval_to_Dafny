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
        _SRC = "import sys\n\n#f = open('input', 'r')\nf = sys.stdin\nn,k = list(map(int, f.readline().split()))\na = list(map(int, f.readline().split()))\naset = set(a)\nst = []\nfailed = False\nai = 0\napp = []\nfor p in range(1, n+1):\n  if p in aset:\n    while ai < k and (len(st)==0 or st[-1]!=p):\n      st.append(a[ai])\n      ai += 1\n    if len(st) == 0 or st[-1] != p:\n      failed = True\n      break\n    st.pop(-1)\n    a += app[::-1]\n    app = []\n  else:\n    if ai != k:\n      st += a[ai:k]\n      ai = k\n    app.append(p)\n\nif failed:\n  print(-1)\nelse:\n  print(' '.join(map(str, a + app[::-1])))\n"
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
