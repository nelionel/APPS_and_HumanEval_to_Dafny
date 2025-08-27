import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 1 3 7\n') == '3\n'
    assert solve('15\n1 3 5 2 1 3 2 8 8 6 2 6 11 1 1\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
