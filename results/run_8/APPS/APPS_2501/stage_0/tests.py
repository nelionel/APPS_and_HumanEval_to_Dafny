import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n2 3 3 1 3 1\n') == '3\n'
    assert solve('6\n5 2 4 2 8 8\n') == '0\n'
    assert solve('32\n3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4 6 2 6 4 3 3 8 3 2 7 9 5\n') == '22\n'
    print('OK')

if __name__ == '__main__':
    main()
