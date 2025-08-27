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
        _SRC = "import sys\n\nimport math\nfrom math import sqrt\nimport bisect\n \nsmall = 10**5+1\nbig = 10**18+1\n \npos = []\nf = pos.append\n#pos.add(1)\nj = 2\nwhile True:\n    #if sqrt(j).is_integer():\n    #    j+=1\n    #    continue\n    j2 = j*j\n    i = j*j2\n    if i>=big:\n        break\n    #if int(i**0.5+0.5)**2==i:\n    #    j+=1\n    #    continue\n    while i<big:\n        f(i)\n        i *= j2\n    j += 1\npos2 = [p for p in pos if not sqrt(p).is_integer()]\npos2.sort()\nprev = -1\npos = []\nf = pos.append\nfor p in pos2:\n    if p==prev:\n        continue\n    f(p)\n    prev = p\n \n \n \nq = int(input())\n#inp = [int(x) for line in sys.stdin for x in line.split()]\n#ii = 0\nout = []\nfor line in sys.stdin:\n    L,R = line.split()\n    L = int(L)\n    R = int(R)\n    \n \n    #ii+=2\n    a = -1\n    b = len(pos)\n    \n    \n    while b-a>1:\n        m = (a+b)//2\n        if pos[m]<L:\n            a=m\n        else:\n            b=m\n    under = a\n    #under = bisect.bisect_left(pos,L)\n    #if under<len(pos) and pos[under]>=L:\n    #    under -= 1\n    \n    a = -1\n    b = len(pos)\n    \n    \n    \n    while b-a>1:\n        m = (a+b)//2\n        if pos[m]<=R:\n            a = m\n        else:\n            b = m\n    upper = a\n    #upper = bisect.bisect_left(pos,R+1)-1\n    Lupp = max(int(sqrt(L)-1),0)\n    while Lupp*Lupp<L:\n        Lupp+=1\n    \n    Rdown = int(sqrt(R))+1\n    while Rdown*Rdown>R:\n        Rdown-=1\n \n    count = max(0,Rdown-Lupp+1)\n    out.append(str(upper-under+count))\nprint('\\n'.join(out))"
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
