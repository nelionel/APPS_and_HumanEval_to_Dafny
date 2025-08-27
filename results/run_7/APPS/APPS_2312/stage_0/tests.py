import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n6\n4 3 0 1 2 0\n2\n2 5\n') == 'YES\nNO\n'
    assert solve('1\n3\n1 1 2\n') == 'YES\n'
    assert solve('1\n3\n1 1 1\n') == 'YES\n'
    assert solve('1\n3\n1 2 3\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
