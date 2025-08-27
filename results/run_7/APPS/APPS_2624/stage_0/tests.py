import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11 3\n-5 -4 -3 -2 -1 0 1 2 3 4 5\n> 2\n> -4\n< 5\n') == '5 4 -3 -2 -1 0 1 2 -3 4 5\n'
    assert solve('5 5\n0 1 -2 -1 2\n< -2\n< -1\n< 0\n< 1\n< 2\n') == '0 -1 2 -1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
