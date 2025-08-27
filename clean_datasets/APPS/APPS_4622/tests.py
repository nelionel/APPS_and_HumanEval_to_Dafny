import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 6 1 4 5\n') == 'YES\n'
    assert solve('6\n4 1 3 1 6 2\n') == 'NO\n'
    assert solve('2\n10000000 10000000\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
