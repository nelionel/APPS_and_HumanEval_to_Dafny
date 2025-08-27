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
        _SRC = "# Enter your code here. Read input from STDIN. Print output to STDOUT\n\nimport math\ndef custom_diff(a,b):\n    res0 = a[0] - b[0]\n    res1 = a[1] - b[1]\n    res2 = a[2] - b[2]\n    return [res0,res1,res2]\n\ndef dot_product(a,b):\n    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]\n\ndef abs_val(a):\n    tmp_val=a[0]*a[0]+a[1]*a[1]+a[2]*a[2]\n    return math.sqrt(tmp_val)\n\n\n\ndef cross(a, b):\n    c = [a[1]*b[2] - a[2]*b[1],\n         a[2]*b[0] - a[0]*b[2],\n         a[0]*b[1] - a[1]*b[0]]\n\n    return c\n\na_str_ar=input().strip().split()\nb_str_ar=input().strip().split()\nc_str_ar=input().strip().split()\nd_str_ar=input().strip().split()\n\na=list(map(float,a_str_ar))\nb=list(map(float,b_str_ar))\nc=list(map(float,c_str_ar))\nd=list(map(float,d_str_ar))\n\nab=custom_diff(b,a)\nbc=custom_diff(c,b)\ncd=custom_diff(d,c)\n\nx=cross(ab,bc)\ny=cross(bc,cd)\n       \ncosphi_top=dot_product(x,y)\ncosphi_bottom=abs_val(x)*abs_val(y)\ncosphi=cosphi_top/cosphi_bottom\n\nres=math.degrees(math.acos(cosphi))\n\nprint((\"%.2f\" %res))\n"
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
