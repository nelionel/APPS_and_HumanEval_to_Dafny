import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n5\n2 3 1 3 2\n6\n1 1 2 2 2 1\n') == 'YES\n2 1\n1 4\n'
    assert solve('3\n1\n5\n5\n1 1 1 1 1\n2\n2 3\n') == 'NO\n'
    assert solve('4\n6\n2 2 2 2 2 2\n5\n2 2 2 2 2\n3\n2 2 2\n5\n2 2 2 2 2\n') == 'YES\n4 1\n2 5\n'
    assert solve('2\n2\n0 -10000\n2\n10000 0\n') == 'YES\n2 1\n1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
