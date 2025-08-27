import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3\n1 2 1\n5\n1 2 2 3 2\n3\n1 1 2\n4\n1 2 2 1\n10\n1 1 2 2 3 3 4 4 5 5\n') == 'YES\nYES\nNO\nYES\nNO\n'
    assert solve('1\n3\n1 1 1\n') == 'YES\n'
    assert solve('1\n3\n3 3 3\n') == 'YES\n'
    assert solve('1\n3\n2 2 2\n') == 'YES\n'
    assert solve('1\n5\n1 1 1 1 1\n') == 'YES\n'
    assert solve('2\n3\n1 1 1\n3\n1 1 1\n') == 'YES\nYES\n'
    assert solve('1\n6\n1 1 1 1 1 1\n') == 'YES\n'
    assert solve('1\n6\n1 2 1 2 1 2\n') == 'YES\n'
    assert solve('2\n3\n1 1 1\n5\n5 5 5 5 5\n') == 'YES\nYES\n'
    assert solve('1\n6\n1 1 2 2 1 1\n') == 'YES\n'
    assert solve('1\n5\n2 2 2 2 2\n') == 'YES\n'
    assert solve('1\n5\n1 2 3 3 3\n') == 'YES\n'
    assert solve('3\n5\n1 1 1 1 1\n3\n1 1 1\n3\n1 2 1\n') == 'YES\nYES\nYES\n'
    assert solve('1\n4\n2 2 2 2\n') == 'YES\n'
    assert solve('4\n5\n1 2 3 4 4\n5\n1 1 2 3 4\n3\n1 2 1\n3\n1 1 1\n') == 'NO\nNO\nYES\nYES\n'
    assert solve('1\n4\n1 1 1 1\n') == 'YES\n'
    assert solve('1\n10\n1 1 1 4 5 6 7 8 9 10\n') == 'YES\n'
    assert solve('1\n4\n4 3 1 2\n') == 'NO\n'
    assert solve('6\n14\n7 7 8 8 8 8 8 9 9 12 12 13 14 14\n27\n4 4 7 11 14 14 16 16 19 19 19 19 19 19 19 19 19 19 19 19 19 20 20 21 23 23 27\n30\n9 10 16 27 13 24 16 29 3 7 12 1 20 25 30 8 28 24 29 8 26 7 24 2 24 24 26 25 4 18\n25\n1 4 6 6 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 15 16 20\n21\n12 5 15 5 1 7 20 5 6 16 10 15 10 4 21 19 7 11 3 13 13\n13\n2 2 4 10 4 6 6 8 13 11 4 13 1\n') == 'YES\nYES\nYES\nYES\nYES\nYES\n'
    assert solve('1\n3\n2 2 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
