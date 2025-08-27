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
        _SRC = "'''\nCreated on Aug 28, 2016\n\n@author: Md. Rezwanul Haque\n'''\ndef gcd(a,b):\n    if b == 0:\n        return a \n    return gcd(b, a%b) \ndef extend_euclid(a,b):\n    if b == 0:\n        return 1,0 \n    else:\n        y,x = extend_euclid(b, a%b)\n        y = y - (a//b)*x\n        return x,y \n\nn,m,k = map(int,input().split())\na = list(map(int,input().split()))\n\nlcm = 1\nfor i in a:\n    lcm = (lcm*i)//gcd(lcm, i)\n    if lcm>n:\n        print('NO')\n        return\nj = 0\nm1 = 1\ns = True\nfor i in range(k):\n    x,y = extend_euclid(m1, a[i])\n    res = m1*x + a[i]*y \n    if (-i-j)%res != 0:\n        s = False\n        break\n    res = (-i-j)//res \n    x,y = x*res , y*res \n    j += m1*x \n    t = m1*a[i]\n    if j>t:\n        j -= (j//t)*t \n    if j<0:\n        j += ((-j+t-1)//t)*t \n    if j == 0:\n        j = t \n    m1 = (m1*a[i])//gcd(m1, a[i])\n    \nif j+k-1 >m or s == False:\n    print('NO')\n    return\nb = [gcd(lcm, j+i) for i in range(k)]\nfor i in range(k):\n    if (a[i] != b[i]):\n        print('NO')\n        return\nprint('YES')"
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
