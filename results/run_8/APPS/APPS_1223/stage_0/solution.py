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
        _SRC = "def main():\n    class unionfind():\n        #size:\u8981\u7d20\u6570,tree\uff1aunionfind\u6728\n        def __init__(self,size):#self,\u8981\u7d20\u6570\n            self.size=size\n            self.tree=[i for i in range(self.size)]#root,depth\n        \n        #root\u3092\u63a2\u3059\n        def root(self,index):\n            temp_list=[]\n            temp=self.tree[index]\n            while index!=temp:\n                temp_list.append(index)\n                index=temp\n                temp=self.tree[index]\n            for i in temp_list:\n                self.tree[i]=index\n            return index\n        \n        #\u7d50\u5408\n        def unite_r(self,index1,index2):\n            r1=self.root(index1)\n            r2=self.root(index2)\n            if r1<r2:\n                self.tree[r1]=r2\n            else:\n                self.tree[r2]=r1\n\n        def unite_l(self,index1,index2):\n            r1=self.root(index1)\n            r2=self.root(index2)\n            if r1>r2:\n                self.tree[r1]=r2\n            else:\n                self.tree[r2]=r1\n\n        #\u540c\u3058\u304b\u5224\u5b9a\n        def same(self,index1,index2):\n            r1=self.root(index1)\n            r2=self.root(index2)\n            return r1==r2\n            \n    n=int(input())\n    a=list(map(int,input().split()))\n    d=[0]*n\n    for i,j in enumerate(a):\n        d[j-1]=i+2\n    vis=[False]*(n+4)\n    u_r=unionfind(n+4)\n    u_l=unionfind(n+4)\n    ans=0\n    for j,i in enumerate(d[:-1]):\n        vis[i]=True\n        if vis[i+1]==True:\n            u_r.unite_r(i,i+1)\n            u_l.unite_l(i,i+1)\n            k1=u_r.root(i+1)+1\n        else:\n            k1=i+1\n        if vis[k1+1]==True:\n            cnt1=u_r.root(k1+1)+1\n        else:\n            cnt1=k1+1\n        cnt1=min(cnt1,n+2)\n        if vis[i-1]==True:\n            u_r.unite_r(i,i-1)\n            u_l.unite_l(i,i-1)\n            k2=u_l.root(i-1)-1\n        else:\n            k2=i-1\n        if vis[k2-1]==True:\n            cnt2=u_l.root(k2-1)-1\n        else:\n            cnt2=k2-1\n        cnt2=max(cnt2,1)\n        ans+=((k2-cnt2)*(k1-i)+(cnt1-k1)*(i-k2))*(j+1)\n    print(ans)\nmain()"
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
