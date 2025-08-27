import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 3\n') == '1\n'
    assert solve('3\n5 6 5\n') == '2\n'
    assert solve('9\n2 1 3 5 4 1 2 3 1\n') == '3\n'
    assert solve('6\n4 6 7 8 6 4\n') == '5\n'
    assert solve('2\n1000000000 1000000000\n') == '1\n'
    assert solve('42\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '1\n'
    assert solve('2\n10000000 10000000\n') == '1\n'
    assert solve('5\n100000000 100000001 100000000 100000001 100000000\n') == '2\n'
    assert solve('9\n4 3 4 3 4 1 3 3 1\n') == '3\n'
    assert solve('3\n10000000 1000000000 10000000\n') == '2\n'
    assert solve('12\n5 6 6 5 6 1 9 9 9 9 9 1\n') == '6\n'
    assert solve('5\n5 5 1 2 1\n') == '2\n'
    assert solve('5\n2 2 1 3 1\n') == '2\n'
    assert solve('3\n1000000000 1000000000 1000000000\n') == '1\n'
    assert solve('3\n100000005 1000000000 100000005\n') == '2\n'
    assert solve('5\n1 2 2 2 1\n') == '4\n'
    assert solve('3\n10000 1000000 10000\n') == '2\n'
    assert solve('3\n999999999 999999998 999999998\n') == '1\n'
    assert solve('6\n2 1 1 2 3 4\n') == '1\n'
    assert solve('4\n1000000000 900000000 900000000 1000000000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
