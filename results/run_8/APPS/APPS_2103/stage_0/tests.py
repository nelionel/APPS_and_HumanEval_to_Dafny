import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '0 1 2 '
    assert solve('4\n0 0 0 2\n') == '1 3 4 0 '
    assert solve('3\n1 1 3\n') == '0 2 1 '
    assert solve('7\n0 0 2 2 5 5 6\n') == '1 3 0 4 2 7 5 '
    assert solve('10\n1 2 3 4 4 4 7 7 7 10\n') == '0 1 2 3 5 6 4 8 9 7 '
    assert solve('1\n1\n') == '0 '
    assert solve('1\n0\n') == '1 '
    print('OK')

if __name__ == '__main__':
    main()
