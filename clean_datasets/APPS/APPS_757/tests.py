import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5 3\n3 1 2\n') == '1\n'
    assert solve('4 7 2\n3 3 2 4\n') == '2\n'
    assert solve('5 5 1\n1 3 1 2 1\n') == '-1\n'
    assert solve('4 5 8\n3 2 4 3\n') == '0\n'
    assert solve('5 10 1\n4 3 4 2 4\n') == '3\n'
    assert solve('7 13 2\n5 3 4 1 2 1 2\n') == '5\n'
    assert solve('7 17 5\n1 6 2 1 1 4 3\n') == '-1\n'
    assert solve('10 25 7\n5 7 4 8 3 3 5 4 5 5\n') == '4\n'
    assert solve('10 8 4\n1 1 2 1 3 1 3 1 4 2\n') == '2\n'
    assert solve('13 20 9\n2 9 2 2 5 11 10 10 13 4 6 11 14\n') == '1\n'
    assert solve('9 30 8\n3 6 10 8 1 5 3 9 3\n') == '3\n'
    assert solve('15 26 4\n3 6 7 1 5 2 4 4 7 3 8 7 2 4 8\n') == '4\n'
    assert solve('20 20 3\n6 6 5 1 7 8 8 6 10 7 8 5 6 8 1 7 10 6 2 7\n') == '2\n'
    assert solve('10 30 5\n4 5 3 3 4 4 4 3 5 1\n') == '9\n'
    assert solve('20 30 1\n12 19 16 2 11 19 1 15 13 13 3 10 1 18 7 5 6 8 9 1\n') == '2\n'
    assert solve('50 50 2\n2 2 4 5 2 1 5 4 5 4 5 2 1 2 3 3 5 1 2 2 1 3 4 5 5 4 3 2 2 1 3 2 3 2 4 4 1 3 5 4 3 2 4 3 4 4 4 4 3 4\n') == '14\n'
    assert solve('5 50 6\n2 1 3 1 3\n') == '-1\n'
    assert solve('20 50 10\n5 4 3 6 3 7 2 3 7 8 6 3 8 3 3 5 1 9 6 2\n') == '7\n'
    assert solve('40 40 3\n2 1 4 2 4 2 3 3 3 3 1 2 3 2 2 3 4 2 3 1 2 4 1 4 1 4 3 3 1 1 3 1 3 4 4 3 1 1 2 4\n') == '14\n'
    assert solve('33 49 16\n40 16 48 49 30 28 8 6 48 39 48 6 24 28 30 35 12 23 49 29 31 8 40 18 16 34 43 15 12 33 14 24 13\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
