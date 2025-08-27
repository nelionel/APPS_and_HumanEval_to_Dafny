import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n0 1\n1 1\n') == 'YES\n'
    assert solve('4\n0 1\n1 2\n1 1\n0 2\n') == 'NO\n'
    assert solve('4\n0 1\n1 1\n0 1\n0 2\n') == 'YES\n'
    assert solve('4\n7 1\n4 2\n8 2\n1 8\n') == 'NO\n'
    assert solve('2\n0 8\n0 5\n') == 'YES\n'
    assert solve('3\n7 9\n5 8\n8 2\n') == 'NO\n'
    assert solve('1\n0 8\n') == 'YES\n'
    assert solve('5\n8 10\n7 9\n5 6\n5 2\n10 7\n') == 'NO\n'
    assert solve('7\n0 2\n0 3\n0 2\n0 1\n0 10\n1 10\n0 5\n') == 'YES\n'
    assert solve('6\n0 1\n1 1\n2 1\n1 1\n2 1\n4 1\n') == 'NO\n'
    assert solve('4\n0 1\n1 1\n0 1\n2 1\n') == 'YES\n'
    assert solve('6\n0 1\n1 1\n2 1\n3 1\n4 1\n2 1\n') == 'YES\n'
    assert solve('3\n0 1\n0 1\n2 1\n') == 'NO\n'
    assert solve('1\n1 100000\n') == 'NO\n'
    assert solve('2\n99 1\n99 1\n') == 'NO\n'
    assert solve('4\n0 1\n0 2\n1 1\n1 2\n') == 'YES\n'
    assert solve('4\n0 1\n0 2\n1 1\n2 1\n') == 'YES\n'
    assert solve('5\n0 1\n1 1\n2 1\n1 1\n3 1\n') == 'YES\n'
    assert solve('4\n0 1\n1 100000\n1 1\n0 100000\n') == 'NO\n'
    assert solve('5\n0 1\n1 1\n2 1\n3 1\n1 1\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
