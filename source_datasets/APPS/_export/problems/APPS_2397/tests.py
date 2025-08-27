import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n-1 -2 5 -4 8\n') == '15\n'
    assert solve('7 6\n-3 0 -1 -2 -2 -4 -1\n') == '-45\n'
    assert solve('4 1\n3 -1 6 0\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
