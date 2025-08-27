import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 4 5\n') == '2\n3 1 4 2 5 '
    assert solve('1\n1000000000\n') == '0\n1000000000 '
    assert solve('2\n1000000000 1\n') == '0\n1000000000 1 '
    print('OK')

if __name__ == '__main__':
    main()
