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
        _SRC = "n,m=map(int,input().strip().split())\r\nconnections={}\r\nfor _ in range(m):\r\n    x,y=map(int,input().strip().split())\r\n    if x not in connections.keys():\r\n        connections[x]=[y]\r\n    else:\r\n        connections[x].append(y)\r\n    if y not in connections.keys():\r\n        connections[y]=[x]\r\n    else:\r\n        connections[y].append(x)\r\ns,t=map(int,input().split())\r\ndistances=[-1]*(n+1)\r\ndistances[s]=0\r\nunvisited=list(range(1,n+1))\r\nwhile unvisited!=[]:\r\n    min1=max(distances)\r\n    v=-1\r\n    flag=0\r\n    for j in unvisited:\r\n        if distances[j]!=-1 and min1>=distances[j]:\r\n            min1=distances[j]\r\n            v=j\r\n    if v==-1:\r\n        break\r\n    unvisited.remove(v)\r\n    for i in connections[v]:\r\n        if i not in unvisited:\r\n            continue\r\n        if distances[i]==-1 or distances[i]>1+distances[v]:\r\n            distances[i]=1+distances[v]\r\n        if i==t:\r\n            flag=1\r\n            break\r\n    if flag==1:\r\n        break\r\nif distances[t]==-1:\r\n    distances[t]=0\r\nprint(distances[t])"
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
