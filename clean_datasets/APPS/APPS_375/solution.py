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
        _SRC = "def check(w, s):\n    j = 0\n    for i in range(len(s)):\n        while j < len(w) and s[i] != w[j]:\n            j += 1\n        if j >= len(w) or s[i] != w[j]:\n            return False\n        j += 1\n    return True\n\nn = int(input())\ns = input()\nt = input()\nst = []\ni = 0\nwhile i < n and s[i] == t[i]:\n    st.append(s[i])\n    i += 1\nw1 = st[:]\nw2 = st[:]\nw3 = st[:]\nw4 = st[:]\nw1.append(s[i])\nw1.append(t[i])\nw3.append(s[i])\nw3.append(t[i])\nw2.append(t[i])\nw2.append(s[i])\nw4.append(t[i])\nw4.append(s[i])\nfor j in range(i + 1, n):\n    w1.append(s[j])\n    w2.append(t[j])\n    w3.append(t[j])\n    w4.append(s[j])\n\nres = set()\nfor ww in (w1, w2, w3, w4):\n    www = ''.join(ww)\n    if check(www, s) and check(www, t):\n        res.add(www)\nprint(len(res))"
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
