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
        _SRC = "def tle():\n    k=0\n    while (k>=0):\n        k+=1\ndef quad(a, b, c):\n    disc = (b**2-4*a*c)\n    if disc<0:\n        disc=0\n        \n    disc = (disc)**0.5\n    \n    return ((-b+disc)/2/a, (-b-disc)/2/a)\n\nx = int(input())\ny = list(map(float, input().strip().split(' ')))\nz = list(map(float, input().strip().split(' ')))\n\npy = [0, y[0]]\nfor i in range(1, x):\n    py.append(py[-1]+y[i])\nz.reverse()\npz = [0, z[0]]\nfor i in range(1, x):\n    pz.append(pz[-1]+z[i])\npz.reverse()\nk = []\nfor i in range(0, x+1):\n    k.append(py[i]+1-pz[i])\nl = [0]\nfor i in range(x):\n    l.append(k[i+1]-k[i])\n    #a[i]+b[i]\n\ns1 = 0\ns2 = 0\navals = []\nbvals = []\n\nfor i in range(1, x+1):\n    a, b = (quad(-1, s1+l[i]-s2, (s1+l[i])*s2-py[i]))\n    \n    if b<0 or l[i]-b<0:\n        a, b = b, a\n    if a<0 and b<0:\n        a=0\n        b=0\n    bvals.append(b)\n    avals.append(l[i]-b)\n    s1+=avals[-1]\n    s2+=bvals[-1]\n    \nfor i in range(len(avals)):\n\n    if abs(avals[i])<=10**(-10):\n        avals[i] = 0\n    if abs(bvals[i])<=10**(-10):\n        bvals[i] = 0\n        \nprint(' '.join([str(i) for i in avals]))\nprint(' '.join([str(i) for i in bvals]))"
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
