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
        _SRC = "from collections import defaultdict as dd\nimport math\nimport sys\n#input=sys.stdin.readline\ndef nn():\n\treturn int(input())\n\ndef li():\n\treturn list(input())\n\ndef mi():\n\treturn list(map(int, input().split()))\n\ndef lm():\n\treturn list(map(int, input().split()))\n\nn,m=mi()\n\nquilt=[]\nfor i in range(n):\n\tquilt.append(li())\ndef getflags(column):\n\tflags=set()\n\tbreaks=[0]\n\tfor i in range(0,len(column)-1):\n\t\tif not column[i]==column[i+1]:\n\t\t\tbreaks.append(i+1)\n\tbreaks.append(len(column))\t\n\t#print(breaks)\n\tfor j in range(1,len(breaks)-2):\n\t\tmidlength=breaks[j+1]-breaks[j]\n\t\tfirstlength=breaks[j]-breaks[j-1]\n\t\tendlength=breaks[j+2]-breaks[j+1]\n\t\tif midlength<=firstlength and midlength<=endlength:\n\t\t\tflags.add(((breaks[j+1],breaks[j]), (column[breaks[j+1]], column[breaks[j]],column[breaks[j-1]])))\n\treturn flags\n\nflagdicts=[0]*m\n\nfor i in range(m):\n\tcol=[row[i] for row in quilt]\n\tflagdicts[i]=getflags(col)\ntotal=0\n#print(flagdicts)\nfor i in range(m):\n\tfor flag in flagdicts[i]:\n\t\tk=1\n\t\t\n\t\twhile i+k<m and flag in flagdicts[i+k]:\n\t\t\tk+=1\n\t\t\t#print(flagdicts[i+k])\n\t\t\t#flagdicts[i+k].remove(flag)\n\t\tfor j in range(1,k):\n\t\t\tflagdicts[i+j].remove(flag)\n\t\ttotal+=k*(k+1)//2\t\t\nprint(total)\n\t\t\t\n\n\n\n\n\n\n\n\n\n\n\n\n\t\t\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"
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
