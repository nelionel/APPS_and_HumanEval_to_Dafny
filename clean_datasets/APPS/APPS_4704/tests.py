import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 2 3 4 5 6\n') == '1\n'
    assert solve('2\n10 -10\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
