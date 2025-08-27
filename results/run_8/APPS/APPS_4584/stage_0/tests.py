import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 1 2 2\n') == '2\n2\n0\n0\n0\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1\n') == '9\n0\n0\n0\n0\n0\n0\n0\n0\n0\n'
    assert solve('7\n1 2 3 4 5 6\n') == '1\n1\n1\n1\n1\n1\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
