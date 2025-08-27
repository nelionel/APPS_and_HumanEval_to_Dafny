import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nonetwone\ntestme\noneoneone\ntwotwo\n') == '2\n6 2 \n0\n\n3\n2 5 8 \n2\n2 5 \n'
    assert solve('10\nonetwonetwooneooonetwooo\ntwo\none\ntwooooo\nttttwo\nttwwoo\nooone\nonnne\noneeeee\noneeeeeeetwooooo\n') == '6\n6 2 13 18 10 21 \n1\n2 \n1\n2 \n1\n2 \n1\n5 \n0\n\n1\n4 \n0\n\n1\n2 \n2\n2 11 \n'
    assert solve('1\nzzzone\n') == '1\n5 \n'
    print('OK')

if __name__ == '__main__':
    main()
