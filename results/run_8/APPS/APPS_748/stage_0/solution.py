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
        _SRC = "\ndef __starting_point():\n    N = int(input())\n    L = [0,0,0,0,0,0,0,0]\n    inp = input()\n    for i in inp.split(' '):\n        L[int(i)]+=1\n    it = N//3\n    fnd = True\n    ans = []\n    for ic in range(it):\n        Tl = []\n        for el in range(len(L)):\n            if L[el]!=0:\n                if len(Tl)==0:\n                    Tl.append(el)\n                    L[el]-=1\n                elif el%Tl[-1]==0:\n                    Tl.append(el)\n                    L[el]-=1\n            if len(Tl)==3:\n                break\n        if len(Tl)==3:\n            ans.append(str(Tl[0])+\" \"+str(Tl[1])+\" \"+str(Tl[2]))\n        else:\n            fnd=False\n            break\n    if fnd:\n        for a in ans:\n            print(a)\n    else:\n        print(\"-1\")\n\n            \n    \n\n__starting_point()"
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
