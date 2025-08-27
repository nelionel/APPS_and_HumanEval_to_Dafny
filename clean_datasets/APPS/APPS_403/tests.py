import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 5\n4 6\n') == '2\n'
    assert solve('2 3 5\n4 7\n') == '2\n'
    assert solve('6 3 5\n12 11 12 11 12 11\n') == '1\n'
    assert solve('1 4 3\n12\n') == '0\n'
    assert solve('10 1 17\n3 1 1 2 1 3 4 4 1 4\n') == '8\n'
    assert solve('3 6 3\n2 5 9\n') == '2\n'
    assert solve('7 26 8\n5 11 8 10 12 12 3\n') == '6\n'
    assert solve('11 5 85\n19 20 6 7 6 2 1 5 8 15 6\n') == '11\n'
    assert solve('7 7 2\n5 2 4 2 4 1 1\n') == '6\n'
    assert solve('8 5 10\n1 7 2 5 2 1 6 5\n') == '6\n'
    assert solve('10 27 34\n11 8 11 5 14 1 12 10 12 6\n') == '9\n'
    assert solve('4 2 2\n1 2 3 1\n') == '3\n'
    assert solve('5 1 45\n7 14 15 7 7\n') == '4\n'
    assert solve('9 7 50\n10 9 10 10 8 3 5 10 2\n') == '8\n'
    assert solve('5 0 0\n100 100 100 200 301\n') == '0\n'
    assert solve('5 1000000000 1000000000\n100 200 300 400 501\n') == '5\n'
    assert solve('1 1 0\n1\n') == '1\n'
    assert solve('1 1 0\n3\n') == '0\n'
    assert solve('1 0 0\n10000\n') == '0\n'
    assert solve('1 0 1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
