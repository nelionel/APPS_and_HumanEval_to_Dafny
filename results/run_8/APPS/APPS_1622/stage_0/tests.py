import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 9\n1 4 3\n2 4\n3 3 1\n1 2 3\n2 2\n3 1 2\n1 3 1\n2 2\n3 1 3\n') == 'YES\nNO\nYES\n'
    assert solve('1 2\n2 1\n3 1 1\n') == 'YES\n'
    assert solve('2 3\n1 2 1\n2 1\n3 2 1\n') == 'NO\n'
    assert solve('2 3\n1 1 2\n2 1\n3 2 1\n') == 'YES\n'
    assert solve('10 10\n2 9\n1 2 1\n1 3 2\n3 1 1\n3 1 1\n2 3\n3 1 1\n3 1 1\n3 1 2\n3 1 1\n') == 'NO\nNO\nNO\nNO\nYES\nNO\n'
    assert solve('10 10\n1 1 2\n2 1\n2 1\n2 1\n1 2 3\n2 1\n3 2 4\n1 3 4\n2 1\n2 1\n') == 'YES\n'
    assert solve('10 10\n2 4\n3 7 1\n3 10 1\n3 7 1\n1 6 3\n3 4 1\n2 6\n1 7 6\n2 7\n3 5 2\n') == 'NO\nNO\nNO\nYES\nNO\n'
    assert solve('5 10\n2 1\n1 4 3\n1 5 2\n3 4 1\n3 4 1\n2 3\n1 2 1\n1 3 1\n3 3 2\n2 3\n') == 'NO\nNO\nYES\n'
    assert solve('10 5\n1 5 4\n2 5\n2 3\n3 7 2\n1 8 4\n') == 'NO\n'
    assert solve('8 8\n2 4\n2 7\n2 6\n3 1 3\n3 8 2\n2 4\n1 3 1\n3 7 2\n') == 'NO\nNO\nYES\n'
    assert solve('2 10\n2 2\n1 2 1\n3 1 1\n3 1 1\n3 1 1\n2 2\n3 1 2\n3 1 1\n3 1 1\n3 1 2\n') == 'NO\nNO\nNO\nYES\nNO\nNO\nYES\n'
    assert solve('2 10\n2 1\n1 1 2\n3 1 1\n2 1\n3 1 2\n2 1\n3 1 2\n2 1\n2 1\n3 1 2\n') == 'YES\nYES\nYES\nYES\n'
    assert solve('5 10\n1 2 1\n1 3 2\n2 3\n1 4 3\n1 5 4\n2 5\n3 1 2\n2 5\n2 5\n2 5\n') == 'YES\n'
    assert solve('5 10\n2 1\n1 1 2\n1 2 3\n2 1\n3 2 2\n3 2 2\n2 1\n3 2 1\n2 1\n1 3 4\n') == 'YES\nYES\nNO\n'
    print('OK')

if __name__ == '__main__':
    main()
