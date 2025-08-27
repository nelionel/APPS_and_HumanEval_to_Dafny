import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n1 2 3 10\n0 0 1 0\n') == '3 '
    assert solve('3 2\n2 3 4 5 6\n1 0 0 0 1\n') == '2 1 '
    assert solve('1 4\n2 4 6 10 15\n1 1 1 1 0\n') == '0 0 0 1 '
    print('OK')

if __name__ == '__main__':
    main()
