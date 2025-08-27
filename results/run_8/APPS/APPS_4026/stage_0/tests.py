import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3 4\n1 2\n5 6\n5 7\n7 4\n8 9\n9 8\n2 5\n1 1\n1 1\n2 2\n2 2\n1 100\n10 10\n10 10\n1 2\n4 5\n8 4\n2 2\n1 1\n1 1\n1 2\n3 4\n1 2\n1 1\n1 1\n') == 'YES\nNO\nYES\nNO\nYES\nYES\n'
    assert solve('1\n2 2\n1 2\n3 4\n1 3\n2 4\n') == 'NO\n'
    assert solve('1\n2 10\n1 2\n3 4\n1 3\n2 4\n') == 'NO\n'
    assert solve('1\n1 2\n2 5\n5 3\n') == 'YES\n'
    assert solve('1\n1 2\n1 2\n2 2\n') == 'YES\n'
    assert solve('1\n1 2\n7 8\n8 9\n') == 'YES\n'
    assert solve('1\n2 2\n1 4\n3 2\n1 3\n4 2\n') == 'NO\n'
    assert solve('2\n1 2\n2 4\n4 3\n1 2\n2 3\n4 5\n') == 'YES\nNO\n'
    assert solve('1\n1 2\n4 7\n7 5\n') == 'YES\n'
    assert solve('1\n1 2\n1 2\n2 1\n') == 'YES\n'
    assert solve('1\n1 2\n2 69\n69 3\n') == 'YES\n'
    assert solve('1\n1 2\n1 3\n3 2\n') == 'YES\n'
    assert solve('1\n1 2\n4 2\n2 3\n') == 'YES\n'
    assert solve('1\n1 3\n1 1\n1 1\n') == 'NO\n'
    assert solve('1\n8 2\n3 5\n10 7\n3 3\n7 9\n5 9\n7 4\n6 8\n3 8\n7 6\n1 6\n5 7\n9 5\n3 8\n1 9\n3 1\n1 10\n') == 'YES\n'
    assert solve('1\n2 4\n1 2\n3 4\n1 3\n2 4\n') == 'NO\n'
    assert solve('1\n1 2\n4 1\n1 2\n') == 'YES\n'
    assert solve('1\n1 2\n1 2\n2 3\n') == 'YES\n'
    assert solve('1\n2 2\n1 2\n3 4\n1 2\n2 3\n') == 'YES\n'
    assert solve('1\n2 4\n1 5\n3 1\n1 3\n5 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
