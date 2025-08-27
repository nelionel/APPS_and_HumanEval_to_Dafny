import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 4 3 5 2\n') == '2\n'
    assert solve('2\n1 2\n') == '1\n'
    assert solve('2\n2 1\n') == '0\n'
    assert solve('9\n1 2 4 9 5 8 7 3 6\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
