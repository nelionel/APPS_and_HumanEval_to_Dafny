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
        _SRC = "n=input()\nrg=[0]*10\nfor i in n: rg[int(i)]+=1\nrl=[]\nff=0\nfor i in range(len(rg)):\n    if rg[i]!=0:\n        rl.append(rg[i])\n        if i==0: ff=1\nfact=[1]\nfc=1\nfor i in range(1,20):\n    fc*=i\n    fact.append(fc)\nrt=[]\nt=0\ndef cfs(d):\n    if d==len(rl):\n        nonlocal t,ff\n        jj=fact[sum(rt)]\n        for i in rt: jj=jj/fact[i]\n        if ff:\n            jjj=fact[sum(rt)-1]\n            jjj=jjj/fact[rt[0]-1]\n            for i in range(1,len(rt)): jjj=jjj/fact[rt[i]]\n            jj-=jjj\n        t+=jj\n        return\n    \n    for i in range(1,rl[d]+1):\n        rt.append(i)\n        cfs(d+1)\n        rt.pop(-1)\n\ncfs(0)\nprint(int(t))\n\n\n        \n            \n    \n\n'''\n////////////////      //////        ///////      //             ///////     //  //   //\n////          //    ///   ///     ///    ///     //            ///  ///     ////     //\n////    ////       ///     ///   ///      ///    //           /////////     ////     ///////\n////     /////    ///       /// ///        ///   //          ///    ///     ////     //   //\n//////////////     ///////////   ///////////     //////     ///     ///     //  //   //   //\n'''\n\n"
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
