import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3 1\n6 0 0\n11 1 0\n9 0 1\n21 1 1\n10 1 0\n8 0 1') == '24\n6 5 1'
    assert solve('6 3 2\n\n6 0 0\n11 1 0\n9 0 1\n21 1 1\n10 1 0\n8 0 1') == '39\n4 6 5'
    print('OK')

if __name__ == '__main__':
    main()
