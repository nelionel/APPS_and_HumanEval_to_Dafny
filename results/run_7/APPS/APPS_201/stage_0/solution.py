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
        _SRC = "import sys\nf = sys.stdin\n\nC, Hr, Hb, Wr, Wb = map(int, f.readline().strip().split())\n\nif Hr/Wr < Hb/Wb:\n    Hr, Hb, Wr, Wb = Hb, Hr, Wb, Wr\n\nif (C % Wr) == 0 and (C // Wr) > 0:\n    print((C // Wr)*Hr)\n    \nelif (C // Wr) == 0:\n    print((C // Wb)*Hb)\n\nelse:\n    nmax =  (C // Wr)\n    pmax = nmax*Hr + ((C - nmax*Wr) // Wb) * Hb\n    dmax = ((C - (nmax-0)*Wr) % Wb)\n    #print(0, pmax, dmax)\n    \n    #\n    #pm1 = (nmax-1)*Hr + ((C - (nmax-1)*Wr) // Wb) * Hb \n    #if pm1>pmax:\n    #    pmax = pm1\n    if  Hr/Wr > Hb/Wb:\n        dx = dmax * (Hb/Wb) / (Hr/Wr - Hb/Wb)    \n    elif  Hr/Wr < Hb/Wb: \n        dx = 0 \n    else:\n        dx = Wb * Wr\n        if Wr<Wb:\n            nmax =  (C // Wb)\n            pmax = nmax*Hb + ((C - nmax*Wb) // Wr) * Hr   \n        if Wr>Wb:\n            nmax =  (C // Wr)\n            pmax = nmax*Hr + ((C - nmax*Wr) // Wb) * Hb   \n            \n    if Wr>Wb and dx>0:    \n        for k in range(1, C//Wr):\n            if k*Wr > dx:\n                break\n            pk = (nmax-k)*Hr + ((C - (nmax-k)*Wr) // Wb) * Hb \n            dk = ((C - (nmax-k)*Wr) % Wb)\n            #print(k, pmax, pk, dk)\n            if pk>pmax:\n                pmax = pk\n            if dk==0 :\n                break\n    elif Wr<Wb and dx>0:   \n        for j in range(1, C//Wb+1):\n            k = nmax - (C-j*Wb)//Wr\n            if k*Wr > dx:\n                break\n            \n            pk = (nmax-k)*Hr + ((C - (nmax-k)*Wr) // Wb) * Hb \n            dk = ((C - (nmax-k)*Wr) % Wb)\n            #print(j, k, pmax, pk, dk, (nmax-k), ((C - (nmax-k)*Wr) // Wb) )\n            if pk>pmax:\n                pmax = pk\n                #dmax = dk\n            if dk==0 :\n                break            \n            \n#    elif Wr<Wb and dx>0:   \n#        for j in range(1, C//Wb+1):\n#            k = (j*Wb - dmax)//Wr\n#            if k*Wr > dx:\n#                break\n#            pk = (nmax-k)*Hr + ((C - (nmax-k)*Wr) // Wb) * Hb \n#            dk = ((C - (nmax-k)*Wr) % Wb)\n#            print(j, k, pmax, pk, dk, (nmax-k), ((C - (nmax-k)*Wr) // Wb) )\n#            if pk>pmax:\n#                pmax = pk\n#                #dmax = dk\n#            if dk==0 :\n#                break\n            \n    print(pmax)    "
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
