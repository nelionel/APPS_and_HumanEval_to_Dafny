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
        _SRC = "import sys\nimport heapq\n\nnnode,nedge,source,dest=list(map(int,sys.stdin.readline().split()))\nsource-=1;dest-=1\nadjl=[[] for _ in range(nnode)]\n\nfor _ in range(nedge):\n\tu,v=list(map(int,sys.stdin.readline().split()))\n\tu-=1;v-=1\n\tadjl[u].append(v)\n\tadjl[v].append(u)\n\n# why not BFS? >.<\ndef dijkstra_from(source):\n\tpq=[]\n\tdist=[10**9]*nnode\n\n\tdist[source]=0\n\theapq.heappush(pq,(dist[source],source))\n\twhile pq:\n\t\tdist_node,node=heapq.heappop(pq)\n\t\tif dist[node]!=dist_node: continue\n\n\t\tfor adj in adjl[node]:\n\t\t\tif dist[adj]>dist_node+1:\n\t\t\t\tdist[adj]=dist_node+1\n\t\t\t\theapq.heappush(pq,(dist[adj],adj))\n\n\treturn dist\n\nd_src=dijkstra_from(source)\nd_dst=dijkstra_from(dest)\n\nassert d_dst[source] == d_src[dest]\n\nans=0\nfor u in range(nnode):\n\tadj_to_u=[False]*u\n\tfor v in adjl[u]:\n\t\tif v<u:\n\t\t\tadj_to_u[v]=True\n\tfor v in range(u):\n\t\tif not adj_to_u[v]:\n\t\t\tif min(\n\t\t\td_dst[u]+d_src[v]+1,\n\t\t\td_src[u]+d_dst[v]+1\n\t\t\t)<d_src[dest]: continue\n\t\t\tans+=1\n\nprint(ans)\n"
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
