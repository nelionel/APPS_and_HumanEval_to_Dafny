import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n3 1 4 1 5 9 2\n') == '4\n'
    assert solve('10\n0 1 2 3 4 5 6 7 8 9\n') == '3\n'
    assert solve('1\n99999\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
