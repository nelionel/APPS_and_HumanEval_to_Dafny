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
        _SRC = "#return if sa contains a real prefix: sb\ndef isPrefix( sa , sb ):\n    if len(sa) <= len(sb):\n        return False\n    return sa[0:len(sb)] == sb\n\ndef getOrder( sa , sb ):\n    for i in range( 0 , min( len(sa) , len(sb) ) ):\n        if sa[i] != sb[i]:\n            return sa[i],sb[i]\n\ntest = False\nif test:\n    fp = open(\"C-4.in\",\"r\")\n    n = int(fp.readline().strip())\n    names = [ fp.readline().strip() for i in range(0,n)]\n    fp.close()\nelse:\n    n = int(input().strip())\n    names = [ input().strip() for i in range(0,n)]\n\ng = [[False]*26 for i in range(0,26)]\n\nres = True\nfor i in range(1,n):\n    if names[i-1] == names[i] or isPrefix( names[i] , names[i-1] ):\n        continue\n    elif isPrefix( names[i-1] , names[i] ):\n        res = False\n        break\n    else:\n        ca,cb = getOrder( names[i-1] , names[i] )\n        #print(ca,\"<\",cb)\n        if g[ord(cb)-ord('a')][ord(ca)-ord('a')]:\n            res = False\n            break\n        else:\n            g[ord(ca)-ord('a')][ord(cb)-ord('a')] = True\n\ndef printG():\n    print(\"  abcdefghijklmnopqrstuvwxyz\")\n    for i in range(0,26):\n        print( chr( ord(\"a\") + i ) , \"\".join( [ \"1\" if x else \"0\" for x in g[i]] ) , sep = \"\")\n#printG()\n\nif not res:\n    print(\"Impossible\")\nelse:\n\n    def getZeroIndegreeNode():\n        for i in range(0,26):\n            if not used[i] and indegree[i] == 0:\n                return i\n        return -1\n    #topo sort\n    theOrder = []\n    indegree = [0] * 26\n    used = [False] * 26\n\n    #calc indegree\n    for i in range(0,26):\n        ithIndegree = 0\n        for j in range(0,26):\n            if g[j][i]: ithIndegree += 1\n        indegree[i] = ithIndegree\n        \n    for i in range(0,26):\n        zeroIndegreeNode = getZeroIndegreeNode()\n        if zeroIndegreeNode == -1:\n            res = False\n            break\n        else:\n            used[zeroIndegreeNode] = True\n            theOrder.append( chr( ord('a') + zeroIndegreeNode ) )\n            for j in range(0,26):\n                if g[zeroIndegreeNode][j]:\n                    indegree[j] -= 1\n\n    if not res:\n        print(\"Impossible\")\n    else:\n        print( \"\".join( theOrder ) )\n"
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
