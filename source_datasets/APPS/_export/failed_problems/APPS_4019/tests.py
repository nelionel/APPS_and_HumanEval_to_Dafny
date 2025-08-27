import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5 1\n1 2\n1 3\n1 4\n2 3\n3 4\n') == 'YES\n2 3\n3 4\n2 1\n'
    assert solve('4 5 3\n1 2\n1 3\n1 4\n2 3\n3 4\n') == 'YES\n4 1\n2 1\n1 3\n'
    assert solve('4 4 3\n1 2\n1 4\n2 3\n3 4\n') == 'NO\n'
    assert solve('2 1 1\n1 2\n') == 'YES\n1 2\n'
    assert solve('3 2 1\n1 2\n3 1\n') == 'NO\n'
    assert solve('3 3 1\n2 3\n1 2\n3 1\n') == 'YES\n1 2\n3 2\n'
    assert solve('4 3 2\n1 2\n1 3\n1 4\n') == 'NO\n'
    assert solve('4 4 1\n4 1\n4 3\n4 2\n1 3\n') == 'YES\n4 2\n4 3\n1 4\n'
    assert solve('4 5 2\n4 1\n2 4\n1 2\n1 3\n4 3\n') == 'YES\n4 3\n2 1\n1 4\n'
    assert solve('4 6 2\n3 2\n2 1\n1 4\n3 1\n3 4\n4 2\n') == 'YES\n1 4\n2 3\n1 2\n'
    assert solve('5 4 2\n3 1\n1 5\n4 5\n4 2\n') == 'YES\n1 3\n2 4\n5 4\n1 5\n'
    assert solve('5 6 3\n1 5\n2 4\n3 5\n4 3\n2 1\n1 4\n') == 'YES\n5 3\n1 2\n4 1\n5 1\n'
    assert solve('5 10 3\n5 3\n1 2\n1 5\n1 3\n4 2\n2 3\n2 5\n3 4\n4 5\n4 1\n') == 'YES\n2 4\n1 5\n3 1\n2 1\n'
    assert solve('6 5 1\n6 5\n4 1\n2 4\n5 4\n2 3\n') == 'YES\n2 3\n5 6\n2 4\n1 4\n5 4\n'
    assert solve('6 6 1\n5 1\n3 4\n2 3\n1 6\n5 4\n3 5\n') == 'NO\n'
    assert solve('6 7 1\n5 1\n4 3\n1 3\n2 3\n1 6\n3 6\n2 1\n') == 'NO\n'
    assert solve('6 8 3\n3 1\n2 3\n4 1\n1 2\n5 4\n6 5\n6 1\n6 4\n') == 'YES\n6 4\n2 1\n1 3\n1 4\n4 5\n'
    assert solve('6 9 1\n5 6\n3 6\n4 2\n4 1\n4 3\n5 1\n2 1\n1 3\n6 2\n') == 'YES\n2 4\n5 6\n2 6\n1 4\n4 3\n'
    assert solve('6 10 3\n1 6\n3 2\n3 4\n1 3\n2 1\n1 4\n5 1\n2 6\n2 5\n4 2\n') == 'YES\n3 1\n4 2\n2 5\n1 6\n1 2\n'
    assert solve('7 6 1\n2 1\n1 3\n7 4\n3 7\n5 2\n4 6\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
