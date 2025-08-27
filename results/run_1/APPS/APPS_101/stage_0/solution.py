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
        _SRC = "def egcd(a, b):\n    x,y, u,v = 0,1, 1,0\n    while a != 0:\n        q, r = b//a, b%a\n        m, n = x-u*q, y-v*q\n        b,a, x,y, u,v = a,r, u,v, m,n\n    gcd = b\n    return gcd, x, y\n\n\nimport math\nn=int(input())\na=int(input())\nb=int(input())\ngcd,x,y=(egcd(a,b))\n\n\nstatus=0\nif((n%gcd)!=0):\n    print(\"NO\")\n    #print(\"point1\")\n\nelse:\n    multiply=n/gcd\n    x1=int(multiply*x)\n    y1=int(multiply*y)\n    #print(\"gcd and soln to n\")\n    #print(gcd,x1,y1)\n    d1=b/gcd\n    d2=a/gcd\n    rangemin= int(math.ceil(-x1/d1))\n    rangemax= int(y1//d2)\n    #print(\"rangemin and rangemax\")\n    #print(rangemin,rangemax)\n    if(rangemin>rangemax):\n        print(\"NO\")\n        #print(\"point2\")\n    else:\n        #print(\"YES\")\n        #solx=x1+rangemin*d1\n        #soly=y1-rangemin*d2\n        m=rangemin\n        while(m<=rangemax):\n            solx=x1+m*d1\n            soly=y1-m*d2\n            if(solx>=0 and soly>=0):\n                print(\"YES\")\n                status=1\n                print(str(int(solx))+\" \"+str(int(soly)))\n                break\n            m=m+1\n\n        if(status==0):\n            print(\"NO\")\n            #print(\"point3\")\n                \n        \n"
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
