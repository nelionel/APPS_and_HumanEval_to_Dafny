import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 2 1 7 2\n') == 'YES\n3\n1 2 3\n3 4 5\n1 2 3\n'
    assert solve('4\n10 4 49 22\n') == 'NO\n'
    assert solve('4\n1 3 2 2\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
