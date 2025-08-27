import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3\n2 3 4\n3 3 3\n3\n3 3 3\n2 3 4\n4\n2 3 4 5\n3 7 2 2\n4\n4 5 2 3\n2 3 2 7\n2\n1 1\n10 10\n') == 'YES\nYES\nNO\nYES\nYES\n'
    assert solve('1\n2\n1 1000000000\n1000000000 1\n') == 'YES\n'
    assert solve('3\n10\n3 3 2 3 2 5 1 2 6 3\n6 5 2 5 6 2 4 2 1 2\n20\n9 1 10 1 17 7 5 5 8 1 1 2 7 1 4 2 3 7 6 3\n2 6 3 2 37 1 5 5 2 5 1 3 21 15 1 7 7 5 1 1\n20\n9 1 9 5 5 1 3 2 6 3 6 1 2 5 11 7 3 5 14 2\n11 14 6 4 6 8 8 2 9 9 6 5 3 2 5 7 1 9 14 1\n') == 'NO\nNO\nNO\n'
    assert solve('1\n5\n8 7 8 6 10\n6 4 10 4 12\n') == 'NO\n'
    assert solve('1\n9\n7 6 7 10 5 7 10 8 7\n5 8 6 8 6 9 10 1 13\n') == 'NO\n'
    assert solve('1\n2\n1000000000 1000000000\n1000000000 999999999\n') == 'NO\n'
    assert solve('1\n4\n3 3 3 3\n3 3 3 2\n') == 'NO\n'
    assert solve('5\n2\n12 12\n9 9\n3\n3 3 3\n2 3 4\n4\n2 3 4 5\n3 7 2 2\n4\n4 5 2 3\n2 3 2 7\n2\n1 1\n10 10\n') == 'NO\nYES\nNO\nYES\nYES\n'
    print('OK')

if __name__ == '__main__':
    main()
