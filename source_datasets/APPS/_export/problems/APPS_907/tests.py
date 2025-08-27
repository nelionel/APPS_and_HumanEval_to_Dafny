import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n') == 'NO\n'
    assert solve('5 4\n1 2\n2 3\n3 4\n4 5\n') == 'YES\n'
    assert solve('300000 5\n1 2\n1 2\n1 2\n1 2\n1 2\n') == 'YES\n'
    assert solve('2 1\n1 2\n') == 'YES\n'
    assert solve('6 9\n6 2\n4 2\n3 6\n4 6\n2 6\n1 4\n2 6\n4 5\n4 2\n') == 'YES\n'
    assert solve('4 6\n3 4\n4 2\n3 2\n2 1\n1 2\n3 1\n') == 'YES\n'
    assert solve('5 8\n3 2\n5 3\n1 4\n4 5\n3 1\n4 2\n3 5\n2 4\n') == 'YES\n'
    assert solve('4 8\n1 4\n1 3\n3 2\n4 3\n2 3\n1 3\n2 4\n4 1\n') == 'YES\n'
    assert solve('9 10\n6 5\n9 8\n7 8\n4 5\n5 8\n3 5\n7 8\n9 8\n8 5\n1 5\n') == 'YES\n'
    assert solve('7 5\n6 5\n1 4\n6 5\n4 5\n7 4\n') == 'YES\n'
    assert solve('7 5\n6 4\n1 4\n6 4\n2 4\n6 4\n') == 'YES\n'
    assert solve('7 5\n6 1\n1 3\n2 1\n7 3\n7 1\n') == 'YES\n'
    assert solve('7 5\n7 1\n5 1\n2 7\n1 3\n6 7\n') == 'YES\n'
    assert solve('7 5\n1 6\n1 3\n7 3\n7 1\n2 1\n') == 'YES\n'
    assert solve('4 1\n1 2\n') == 'YES\n'
    assert solve('4 2\n1 2\n3 4\n') == 'YES\n'
    assert solve('4 4\n1 2\n3 4\n1 4\n2 3\n') == 'YES\n'
    assert solve('4 5\n1 2\n1 3\n1 4\n2 3\n2 4\n') == 'YES\n'
    assert solve('4 3\n1 2\n1 3\n1 4\n') == 'YES\n'
    assert solve('4 3\n1 2\n2 3\n3 1\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
