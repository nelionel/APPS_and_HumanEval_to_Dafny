import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 5\n3 2 5 4\n0\n2 1 2\n1 1\n2 6 7\n') == '4 4 1 4 4 2 2 '
    assert solve('7 2\n0\n0\n') == '1 1 1 1 1 1 1 '
    print('OK')

if __name__ == '__main__':
    main()
