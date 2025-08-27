import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 3\n2 1\n') == 'YES\n'
    assert solve('5 5\n3 3\n3 3\n') == 'NO\n'
    assert solve('4 2\n2 3\n1 2\n') == 'YES\n'
    assert solve('3 3\n1 1\n1 1\n') == 'YES\n'
    assert solve('1000 1000\n999 999\n1 1000\n') == 'YES\n'
    assert solve('7 7\n5 5\n2 4\n') == 'YES\n'
    assert solve('3 3\n2 2\n2 2\n') == 'NO\n'
    assert solve('2 9\n5 1\n3 2\n') == 'YES\n'
    assert solve('9 9\n3 8\n5 2\n') == 'YES\n'
    assert solve('10 10\n10 5\n4 3\n') == 'YES\n'
    assert solve('10 6\n10 1\n5 7\n') == 'YES\n'
    assert solve('6 10\n6 3\n6 2\n') == 'YES\n'
    assert solve('7 10\n7 5\n1 7\n') == 'YES\n'
    assert solve('10 10\n7 4\n3 5\n') == 'YES\n'
    assert solve('4 10\n1 1\n9 3\n') == 'YES\n'
    assert solve('8 7\n1 7\n3 2\n') == 'YES\n'
    assert solve('5 10\n5 2\n3 5\n') == 'YES\n'
    assert solve('9 9\n9 7\n2 9\n') == 'YES\n'
    assert solve('8 10\n3 8\n7 4\n') == 'YES\n'
    assert solve('10 10\n6 6\n4 9\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
