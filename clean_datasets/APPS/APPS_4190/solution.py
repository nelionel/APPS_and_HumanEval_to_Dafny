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
        _SRC = "# input = io.BytesIO(os.read(0, os.fstat(0).st_size)).readline\n# input = io.StringIO(os.read(0, os.fstat(0).st_size).decode()).readline\nii = lambda:int(input())\nkk=lambda:map(int,input().split())\n# k2=lambda:map(lambda x:int(x)-1, input().split())\nll=lambda:list(kk())\nn = ii()\n\nparents, rank = [-1]*n, [0]*n\nloc = [i for i in range(n)]\ndef findParent(x):\n\tstack = []\n\tcurr = x\n\twhile parents[curr] != -1:\n\t\tstack.append(curr)\n\t\tcurr = parents[curr]\n\tfor v in stack:\n\t\tparents[v] = curr\n\treturn curr\ndef union(x, y):\n\tbest = None\n\txP, yP = findParent(x), findParent(y)\n\tif rank[x] < rank[y]: best=parents[xP] = yP;\n\telif rank[x] > rank[y]: best=parents[yP] = xP\n\telse:\n\t\tbest=parents[yP] = xP\n\t\trank[xP]+=1\n\tif values[loc[best]] == 0:\n\t\tloc[best] = loc[xP] if yP is best else loc[yP]\n\na = kk()\nvalues = [0]*n\ntbp=[]\nfor x in kk(): values[x]+=1\nfor i in range(n):\n\tif values[i] == 0: union(i, (i+1)%n)\nfor v in a:\n\tp = loc[findParent((n-v)%n)]\n\n\ttbp.append((v+p)%n)\n\tvalues[p]-=1\n\tif values[p] == 0: union(p, (p+1)%n)\nprint(*tbp)"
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
