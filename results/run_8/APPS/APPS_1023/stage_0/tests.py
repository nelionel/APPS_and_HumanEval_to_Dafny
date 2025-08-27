import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5 1 1 2\n1 3 5 7\n1 2 3 9 10\n') == '11\n'
    assert solve('2 2 4 4 2\n1 10\n10 20\n') == '-1\n'
    assert solve('4 3 2 3 1\n1 999999998 999999999 1000000000\n3 4 1000000000\n') == '1000000003\n'
    assert solve('1 1 1 1 1\n1\n2\n') == '-1\n'
    assert solve('5 10 20 10 3\n7 9 18 19 20\n3 6 7 8 9 10 14 15 16 17\n') == '-1\n'
    assert solve('10 5 17 10 3\n6 7 8 10 15 16 17 19 20 21\n1 5 8 16 17\n') == '-1\n'
    assert solve('10 11 4 5 10\n1 2 3 4 5 6 7 8 9 10\n16 17 18 19 20 21 22 23 24 25 26\n') == '-1\n'
    assert solve('2 2 1 1 1\n1 2\n3 4\n') == '5\n'
    assert solve('2 2 10 10 1\n1 2\n3 4\n') == '-1\n'
    assert solve('2 2 10 10 1\n1 2\n11 12\n') == '22\n'
    assert solve('2 2 10 10 2\n1 2\n11 12\n') == '-1\n'
    assert solve('5 3 1 1 4\n1 2 3 4 5\n4 100 1000\n') == '-1\n'
    assert solve('2 1 2 1 1\n1 2\n5\n') == '-1\n'
    assert solve('2 2 1 1 1\n1 2\n1 3\n') == '-1\n'
    assert solve('1 5 1 1 1\n1\n10 11 12 13 14\n') == '-1\n'
    assert solve('3 3 1 1 1\n1 2 3\n2 15 16\n') == '16\n'
    assert solve('2 2 1 1 1\n1 5\n2 3\n') == '-1\n'
    assert solve('2 2 2 1 1\n1 4\n3 4\n') == '-1\n'
    assert solve('3 3 1 1 1\n1 10 100\n2 3 4\n') == '-1\n'
    assert solve('5 12 50 1 4\n1 2 3 4 5\n1 2 3 4 5 6 7 8 9 10 100 1000\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
