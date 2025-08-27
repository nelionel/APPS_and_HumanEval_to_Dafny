import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1000 8\n1 3 4 5 6 7 8 9\n') == '2000\n'
    assert solve('9999 1\n0\n') == '9999\n'
    print('OK')

if __name__ == '__main__':
    main()
