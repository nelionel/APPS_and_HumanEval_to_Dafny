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
        _SRC = "from collections import defaultdict as dd\nimport math\ndef nn():\n\treturn int(input())\n\ndef li():\n\treturn list(input())\n\ndef mi():\n\treturn list(map(int, input().split()))\n\ndef lm():\n\treturn list(map(int, input().split()))\n\n\nn, q=mi()\n\nints=[]\n\n\nfor _ in range(q):\n\tst, end=mi()\n\tints.append((st,end))\n\n\ncoverage=[10]+[0]*n\n\nfor st, end in ints:\n\tfor i in range(st,end+1):\n\t\tcoverage[i]+=1\n\ntotal=-1\n\nfor val in coverage:\n\tif not val==0:\n\t\ttotal+=1\n\nsinglecount=0\ndoublecount=0\n\nsingles=[0]*(n+1)\n#print(total)\ndoubles=[0]*(n+1)\nfor i in range(len(coverage)):\n\t#print(i,singles)\n\tif coverage[i]==1:\n\t\tsinglecount+=1\n\tif coverage[i]==2:\n\t\tdoublecount+=1\n\tsingles[i]=singlecount\n\tdoubles[i]=doublecount\nmaxtotal=0\nfor i in range(len(ints)):\n\tfor j in range(i+1, len(ints)):\n\t\tst1=min(ints[i][0],ints[j][0])\n\t\tend1=min(ints[i][1],ints[j][1])\n\t\tst2, end2=max(ints[i][0],ints[j][0]), max(ints[i][1],ints[j][1])\n\t\t#assume st1<=st2\n\t\tif end1<st2:\n\t\t\tcurtotal=total-(singles[end1]-singles[st1-1])-(singles[end2]-singles[st2-1])\n\t\telif end1<end2:\n\t\t\tcurtotal=total-(singles[st2-1]-singles[st1-1])-(doubles[end1]-doubles[st2-1])-(singles[end2]-singles[end1])\n\t\telse:\n\t\t\tcurtotal=total-(singles[st2-1]-singles[st1-1])-(doubles[end2]-doubles[st2-1])-(singles[end1]-singles[end2])\n\t\tmaxtotal=max(maxtotal,curtotal)\n\nprint(maxtotal)\n\t\t\n\n\n\n\n\n\n\n"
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
