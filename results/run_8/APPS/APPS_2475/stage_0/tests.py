import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n0 2 5 1 0\n') == '3\n'
    assert solve('6\n0 10 -7 -4 -13 0\n') == '0\n'
    assert solve('11\n0 -4 0 -99 31 14 -15 -39 43 18 0\n') == '59\n'
    print('OK')

if __name__ == '__main__':
    main()
