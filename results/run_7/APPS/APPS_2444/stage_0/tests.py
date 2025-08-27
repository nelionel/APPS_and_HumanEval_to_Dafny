import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 314\n0 310 942 628 0\n') == '314 628 1256 942 1570 \n'
    assert solve('1 1\n1\n') == '2 \n'
    assert solve('1 1000000000\n999999999\n') == '1999999999 \n'
    print('OK')

if __name__ == '__main__':
    main()
