import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n1 1 2 2 5\n') == '1\n'
    assert solve('4 4\n1 1 2 2\n') == '0\n'
    assert solve('10 3\n5 1 3 2 4 1 1 2 3 4\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
