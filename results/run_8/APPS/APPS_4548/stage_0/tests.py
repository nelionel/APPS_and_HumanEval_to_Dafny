import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3 3\n1 2 4\n') == '1\n'
    assert solve('7 3 2\n4 5 6\n') == '0\n'
    assert solve('10 7 5\n1 2 3 4 6 8 9\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
