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
        _SRC = "\"\"\"\n\tAuthor\t\t: Arif Ahmad\n\tDate  \t\t: \n\tAlgo  \t\t: \n\tDifficulty\t: \n\"\"\"\nfrom sys import stdin, stdout\nfrom collections import deque\n\ng = None # contains the actual graph\nh = None # h[x][y] represents the component in which cell (x,y) belongs\nr = None\nc = None\nvisited = None\ntotal = None\ncomp = None\ndx = [-1, 0, 0, 1]\ndy = [0, -1, 1, 0]\n\n\ndef bfs(x, y):\n\tnonlocal total\n\t\n\tq = deque([(x, y)])\n\ttotal += 1\n\tvisited[x][y] = True\n\th[x][y] = comp\n\twhile q:\n\t\tx, y = q.pop()\n\t\t#print('comp:', comp, 'cell:', x, y)\n\t\tfor k in range(4):\n\t\t\t#print('loop:', k)\n\t\t\tnx = x + dx[k]\n\t\t\tny = y + dy[k]\n\t\t\t#print(visited)\n\t\t\t#print('new cell:', nx, ny, 'check:', nx>=0 , nx<r , ny>=0 , ny<c , visited[nx][ny]==False , g[nx][ny]=='.')\n\t\t\tif nx>=0 and nx<r and ny>=0 and ny<c and visited[nx][ny]==False and g[nx][ny]=='.':\n\t\t\t\tq.appendleft((nx, ny))\n\t\t\t\ttotal += 1\n\t\t\t\tvisited[nx][ny] = True\n\t\t\t\th[nx][ny] = comp\n\n\ndef main():\n\tnonlocal g, h, r, c, visited, comp, total\n\n\tr, c = [int(_) for _ in stdin.readline().split()]\n\n\tg = []\n\tfor i in range(r):\n\t\tline = stdin.readline()\n\t\tg.append(list(line))\n\n\tcomponent = []\n\th = [[-1 for i in range(c)] for j in range(r)]\n\tvisited = [[False for i in range(c)] for j in range(r)]\n\t#print(visited)\n\n\tfor i in range(r):\n\t\tfor j in range(c):\n\t\t\tif visited[i][j] == False and g[i][j] == '.':\n\t\t\t\tcomp = len(component)\n\t\t\t\ttotal = 0\n\t\t\t\t#print('calling bfs', i, j)\n\t\t\t\tbfs(i, j)\n\t\t\t\tcomponent.append(total)\n\n\tfor x in range(r):\n\t\tfor y in range(c):\n\t\t\tif g[x][y] == '*':\n\t\t\t\tans = 0\n\t\t\t\tidx = set()\n\t\t\t\tfor k in range(4):\n\t\t\t\t\tnx = x + dx[k]\n\t\t\t\t\tny = y + dy[k]\n\t\t\t\t\tif nx>=0 and nx<r and ny>=0 and ny<c and g[nx][ny]=='.':\n\t\t\t\t\t\tidx.add(h[nx][ny])\n\t\t\t\tfor item in idx:\n\t\t\t\t\t#print(component[item])\n\t\t\t\t\tans += component[item]\n\t\t\t\tans += 1\n\t\t\t\tans %= 10\n\t\t\t\tg[x][y] = str(ans)\n\n\t#print(component)\n\tfor i in range(r):\n\t\tstdout.write(''.join(g[i]))\n\n\t\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
