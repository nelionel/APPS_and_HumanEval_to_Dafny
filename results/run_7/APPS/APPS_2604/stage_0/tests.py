import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 4\n7\n7 8 1\n-7 3 2\n0 2 1\n0 -2 2\n-3 -3 1\n0 6 2\n5 3 1') == '2\n'
    assert solve('10 8\n4\n0 0 9\n0 0 10\n1 0 1\n1 0 2') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
