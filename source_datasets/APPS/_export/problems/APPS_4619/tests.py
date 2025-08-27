import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4 2\n2 1 1\n3 3 4\n') == '9\n'
    assert solve('5 4 3\n2 1 1\n3 3 4\n1 4 2\n') == '0\n'
    assert solve('10 10 5\n1 6 1\n4 1 3\n6 9 4\n9 4 2\n3 1 3\n') == '64\n'
    print('OK')

if __name__ == '__main__':
    main()
