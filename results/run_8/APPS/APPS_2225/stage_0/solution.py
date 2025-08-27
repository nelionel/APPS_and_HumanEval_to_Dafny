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
        _SRC = "#!/usr/bin/pypy3\n\nfrom sys import stdin,stderr\nimport random\nimport cProfile\n\ndef readInts(): return map(int,stdin.readline().strip().split())\ndef print_err(*args,**kwargs): print(*args,file=stderr,**kwargs)\n    \ndef solve(vs):\n    return None\n\ndef generate_tree(n,ns):\n    out = [0 for _ in range(2**(n+1))]\n    def gt(nix,left,right,op):\n        if left+1==right:\n            out[nix] = ns[left]\n            return out[nix]\n        mid = (left+right)//2\n        nL = nix*2+1\n        nR = nix*2+2\n        vL = gt(nL,left,mid,not op)\n        vR = gt(nR,mid,right,not op)\n        if op: v = vL ^ vR\n        else: v = vL | vR\n        out[nix] = v\n        return v\n    gt(0,0,2**n,n%2==0)\n    return out\n\ndef alter_tree2(n,t,p,b):\n    def at(nix,width,offp,op):\n        if width==1:\n            t[nix]=b\n            return b\n        width //= 2\n        nL = nix*2+1\n        nR = nix*2+2\n        vL = t[nL]\n        vR = t[nR]\n        if offp >= width: vR = at(nR,width,offp-width,not op)\n        else: vL = at(nL,width,offp,not op)\n        if op: v = vL ^ vR\n        else: v = vL | vR\n        t[nix] = v\n        return v\n    at(0,2**n,p,n%2==0)\n            \ndef alter_tree(n,t,p,b):\n    width = 2**n\n    s = []\n    nix = 0\n    op = (n%2==0)\n    while width>1:\n        width //= 2\n        #print(nix)\n        if p >= width:\n            nix2 = 2*nix+2\n            s.append( (nix,nix2-1) )\n            p -= width\n        else:\n            nix2 = 2*nix+1\n            s.append( (nix,nix2+1) )\n        nix = nix2\n        op = not op\n    #print(nix)\n    t[nix] = b\n    v = b\n    while s:\n        nix,nixO = s.pop()\n        if op: v |= t[nixO]\n        else: v ^= t[nixO]\n        t[nix] = v        \n        op = not op\n    return\n    \ndef run():\n    n,m = readInts()    \n    axs = list(readInts())\n    t = generate_tree(n,axs)\n    for _ in range(m):\n        p,b = readInts()\n        alter_tree(n,t,p-1,b)\n        print(t[0])\n\ndef test():\n    n = 17\n    ns = []\n    vs100 = list(range(100))\n    for _ in range(2**17):\n        ns.append(random.choice(vs100))        \n    t = generate_tree(n,ns)\n    t2 = generate_tree(n,ns)\n    for _ in range(100000):\n        v1 = random.choice(vs100)\n        v2 = random.choice(vs100)\n        alter_tree(n,t,v1,v2)\n        alter_tree2(n,t2,v1,v2)\n    print(all(map(lambda x: x[0]==x[1],zip(t,t2))))\n    print(t[0]==t2[0])\n    \nrun()\n"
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
