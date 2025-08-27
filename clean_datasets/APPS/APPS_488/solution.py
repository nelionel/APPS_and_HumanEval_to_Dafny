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
        _SRC = "s = input()\n\ncur_len = 1\na = []\nchar = []\nfor i in range(1, len(s)):\n    if s[i] == s[i-1]: cur_len += 1\n    else:\n      a.append(cur_len)\n      char.append(s[i-1])\n      cur_len = 1\n      \na.append(cur_len)\nchar.append(s[len(s)-1])\n\nans = 0\nwhile len(a) > 1:\n    n = len(a)\n    inner_min = 100000000\n    for i in range(1,n-1):\n        if a[i] < inner_min: inner_min = a[i]\n        \n    k = min(a[0], a[n-1],(inner_min + 1)//2)\n    #print(\"a: \", a, \"; k = \", k)\n    b = []\n    new_char = []\n    for i in range(n):\n        if i == 0 or i == n-1:\n            if a[i] > k:\n                b.append(a[i]-k)\n                new_char.append(char[i])\n        else:\n            if a[i] > 2*k:\n                b.append(a[i] - 2*k)\n                new_char.append(char[i])\n##    print(b)\n    ans += k\n    if len(b) > 1:\n        c = [0]*n\n        newnew_char = [new_char[0]]\n        count = 0\n    \n        for i in range(0,len(b)-1):\n            c[count] += b[i]\n            if new_char[i] == new_char[i+1]: continue\n            else:\n                count += 1\n                newnew_char.append(new_char[i+1])\n        if new_char[len(b)-2] == new_char[len(b) - 1]: c[count] += b[len(b)-1]\n        else:\n            #count += 1\n            newnew_char.append(new_char[i+1])\n            c[count] = b[len(b)-1]\n        a = c[:count+1]\n        char = newnew_char[:]\n    else:\n        a = b[:]\n\nprint(ans)\n        \n"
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
