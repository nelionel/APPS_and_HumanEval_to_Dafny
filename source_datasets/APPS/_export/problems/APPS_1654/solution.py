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
        _SRC = "s = input()\nt = input()\nabc = 'abcdefghijklmnopqrstuvwxyz'\ndabc ={}\nfor i in range(26):\n\tdabc[abc[i]] = i\n\nlt = {}\nls = {}\ndd = {}\nls['?'] = 0\nfor i in abc:\n\tlt[i] = 0\n\tls[i] = 0\n\tdd[i] = 0\nfor letter in t:\n\tlt[letter] += 1\nfor letter in s:\n\tls[letter] +=1\n\nX = ls['?']\ndef check(ans):\n\tnonlocal ls, lt, abc, X\n\treturn -sum(min(0, ls[l] - lt[l] * ans) for l in abc) <= X\n\nstart, end = [0, 2000000]\ni = 0\nwhile start < end:\n\tst = start + end\n\tans = (st + st%2)//2\n\tif check(ans):\n\t\tstart = ans\n\telse:\n\t\tend = ans - 1\nans = start\n\n\nfor letter in abc:\n\tdd[letter] = max(0, lt[letter] * ans - ls[letter])\n\tX -= max(0, lt[letter] * ans - ls[letter])\n\ns1 = ['']\nj = 0\nfor i in s:\n\tif i != '?':\n\t\ts1.append(i)\n\telse:\n\t\ttry:\n\t\t\twhile dd[abc[j]] == 0:\n\t\t\t\tj +=1\n\t\t\ts1.append(abc[j])\n\t\t\tdd[abc[j]] -= 1\n\t\texcept:\n\t\t\ts1.append('z')\n\nprint(''.join(s1))\n"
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
