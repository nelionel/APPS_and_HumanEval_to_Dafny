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
        _SRC = "\nfrom sys import stdin,stdout\ninput=stdin.readline\nprint=stdout.write\nm,v=map(int,input().split())\na=[]\nt=0\nfor i in range(m):\n x,y=map(int,input().split())\n a.append([x,y])\na.sort()\nd=0\nre=0\nequip=0\nfor x,y in a:\n if d<x:\n  d=x\n  if y<=v:\n   equip+=y\n   re=v-y\n   if y==v:\n    d+=1\n    re=0\n  elif y>v and y<2*v:\n   equip+=y\n   d+=1\n   re=2*v-y\n  else:\n   equip+=2*v\n   d+=2\n   re=0\n elif d==x:\n  if re==0:\n   if y<=v:\n    equip+=y\n    re=v-y\n    if y==v:\n     d+=1\n     re=0\n   elif y>=v and y<2*v:\n    equip+=y\n    d+=1\n    re=2*v-y\n   else:\n    equip+=2*v\n    d+=2\n    re=0\n  else:\n   if y<re:\n    equip+=y\n    re-=y\n   elif y==re:\n    equip+=y\n    re=0\n    d+=1\n   elif y>re:\n    d+=1\n    equip+=re\n    y-=re\n    if y<v:\n     equip+=y\n     re=v-y\n    elif y>=v:\n     equip+=v\n     re=0\n     d+=1\n elif d==x+1:\n  if re==0:\n   if y<v:\n    equip+=y\n    re=v-y\n   elif y>=v:\n    equip+=v\n    re=0\n    d+=1\n  else:\n   if y<=re:\n    equip+=y\n    re-=y\n    if re==0:d+=1\n   elif y>re:\n    equip+=re\n    re=0\n    d+=1\nprint(str(equip))"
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
