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
        _SRC = "import bisect;\ndef getIntList():\n    return list(map(int, input().split()));\ndef getTransIntList(n):\n    first=getIntList();\n    m=len(first);\n    result=[[0]*n for _ in range(m)];\n    for i in range(m):\n        result[i][0]=first[i];\n    for j in range(1, n):\n        curr=getIntList();\n        for i in range(m):\n            result[i][j]=curr[i];\n    return result;\nn=int(input());\na=getIntList();\nanums=[(a[i], i) for i in range(n)];\nanums.sort();\nlocation=0;\nlength=0;\nk=1;\npieces=[];\ndef upgrade(x):\n    curr=(x, x+1)\n    i=bisect.bisect(pieces, curr);\n    joinLeft=False;\n    joinRight=False;\n    if i>0 and pieces[i-1][1]==x:\n        joinLeft=True;\n    if i<len(pieces) and pieces[i][0]==x+1:\n        joinRight=True;\n    if joinLeft:\n        if joinRight:\n            pieces[i-1]=(pieces[i-1][0], pieces[i][1])\n            pieces.pop(i);\n        else:\n            pieces[i-1]=(pieces[i-1][0], x+1);\n        return pieces[i-1][1]-pieces[i-1][0];\n    else:\n        if joinRight:\n            pieces[i]=(x, pieces[i][1])\n        else:\n            pieces.insert(i, curr);\n        return pieces[i][1]-pieces[i][0];\ncurrLength=0;\ncurrSum=0;\nfor x in anums:\n    currSum+=1;\n    val, num=x;\n    l=upgrade(num);\n    #print(pieces);\n    currLength=max(currLength, l);\n    #print(currLength,\"*\",len(pieces),\"==\",currSum)\n    if currLength*len(pieces)==currSum:\n        currK=val+1;\n        currLocation=len(pieces);\n        if currLocation>location:\n            location=currLocation;\n            k=currK;\n    if (location+2)*currLength-1>n:\n        break;\nprint(k);"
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
