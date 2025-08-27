import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n') == '1\n3 \n2\n2 1 '
    assert solve('9 12\n') == '3\n4 3 2 \n3\n6 5 1 '
    assert solve('8 2\n') == '3\n4 3 1 \n1\n2 '
    assert solve('9 13\n') == '3\n4 3 1 \n3\n6 5 2 '
    assert solve('0 0\n') == '0\n\n0\n'
    assert solve('2 1\n') == '1\n2 \n1\n1 '
    assert solve('0 15\n') == '0\n\n5\n5 4 3 2 1 '
    assert solve('1 14\n') == '1\n1 \n4\n5 4 3 2 '
    assert solve('2 13\n') == '1\n2 \n4\n5 4 3 1 '
    assert solve('4 11\n') == '2\n3 1 \n3\n5 4 2 '
    assert solve('5 10\n') == '2\n3 2 \n3\n5 4 1 '
    assert solve('6 9\n') == '3\n3 2 1 \n2\n5 4 '
    assert solve('7 8\n') == '3\n4 2 1 \n2\n5 3 '
    assert solve('660 6\n') == '33\n36 35 34 33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 \n3\n3 2 1 '
    assert solve('3 12\n') == '2\n2 1 \n3\n5 4 3 '
    assert solve('8 7\n') == '2\n5 3 \n3\n4 2 1 '
    assert solve('9 6\n') == '2\n5 4 \n3\n3 2 1 '
    assert solve('10 5\n') == '3\n5 4 1 \n2\n3 2 '
    assert solve('11 4\n') == '3\n5 4 2 \n2\n3 1 '
    assert solve('12 3\n') == '3\n5 4 3 \n2\n2 1 '
    print('OK')

if __name__ == '__main__':
    main()
