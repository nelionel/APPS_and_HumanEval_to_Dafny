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
        _SRC = "def size(k):\n    return int(math.log2(k))\ndef v2(k):\n    if k%2==1:\n        return 0\n    else:\n        return 1+v2(k//2)\nn=int(input())\ns=list(map(int,input().split()))\nimport math\ns.sort()\nused=[]\nuse=0\nfound={0:1}\ngood=0\nfor guy in s:\n    big=size(guy)\n    if guy not in found:\n        used.append(guy)\n        use+=1\n        new=[]\n        for boi in found:\n            new.append(boi^guy)\n        for guy in new:\n            found[guy]=1\n        if use==big+1:\n            good=use\nif good==0:\n    print(0)\n    print(0)\nelse:\n    useful=used[:good]\n    perm=[\"0\"]\n    curr=0\n    for i in range(2**good-1):\n        curr^=useful[v2(i+1)]\n        perm.append(str(curr))\n    print(good)\n    print(\" \".join(perm))"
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
