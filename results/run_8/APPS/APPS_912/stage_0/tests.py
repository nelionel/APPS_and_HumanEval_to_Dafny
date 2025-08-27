import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 2 3\n1 2 3\n4 3 3\n4 1 2\n10 2 6\n1 2 3 4 5 7\n2 1 1\n2\n100 76 8\n76 75 36 67 41 74 10 77\n') == '2\n0\n4\n0\n2\n'
    assert solve('2\n5 1 4\n3 2 1 4\n5 5 4\n4 5 2 3\n') == '4\n4\n'
    assert solve('1\n10 3 3\n8 10 4\n') == '0\n'
    assert solve('1\n10 1 1\n1\n') == '1\n'
    assert solve('1\n10 10 2\n9 10\n') == '2\n'
    assert solve('1\n10 10 3\n8 9 10\n') == '3\n'
    assert solve('1\n57 57 14\n52 46 55 50 49 48 57 51 47 44 56 53 45 54\n') == '14\n'
    assert solve('1\n463 1 21\n18 21 7 4 20 6 1 10 8 17 9 19 11 16 2 3 14 15 5 12 13\n') == '21\n'
    assert solve('1\n10 9 2\n8 2\n') == '0\n'
    assert solve('1\n10 9 6\n4 6 7 8 10 3\n') == '0\n'
    assert solve('1\n10 1 6\n4 3 1 5 6 2\n') == '6\n'
    assert solve('1\n10 10 6\n8 10 5 7 6 9\n') == '6\n'
    assert solve('1\n10 8 8\n7 10 8 9 6 3 4 5\n') == '6\n'
    assert solve('1\n10 8 6\n4 8 7 9 6 10\n') == '3\n'
    assert solve('1\n10 7 9\n2 10 9 3 5 8 4 7 6\n') == '6\n'
    assert solve('1\n10 2 9\n6 1 8 3 4 7 2 5 9\n') == '8\n'
    assert solve('1\n10 6 9\n8 3 6 10 9 5 2 4 7\n') == '5\n'
    assert solve('1\n100 52 6\n70 44 97 29 41 79\n') == '0\n'
    assert solve('1\n100 1 4\n3 4 1 2\n') == '4\n'
    assert solve('1\n100 100 4\n100 98 99 97\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
