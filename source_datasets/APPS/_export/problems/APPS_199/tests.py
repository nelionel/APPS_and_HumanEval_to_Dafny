import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n4 3 5\n') == '3\n'
    assert solve('3 4\n5 3 4\n') == '2\n'
    assert solve('3 7\n1 2 3\n') == '-1\n'
    assert solve('1 1\n1\n') == '0\n'
    assert solve('1 2\n1\n') == '-1\n'
    assert solve('5 10\n10 10 10 10 10\n') == '8\n'
    assert solve('1 1000000000\n1000000000\n') == '0\n'
    assert solve('1 1000000000000\n42\n') == '-1\n'
    assert solve('3 2\n1 1 5\n') == '1\n'
    assert solve('2 1\n1 100\n') == '1\n'
    assert solve('3 1\n5 10 15\n') == '5\n'
    assert solve('2 1\n1 1000\n') == '1\n'
    assert solve('3 3\n2 4 4\n') == '2\n'
    assert solve('10 1\n1 2 3 4 5 6 7 8 9 10\n') == '1\n'
    assert solve('3 6\n1 99 99\n') == '1\n'
    assert solve('4 1\n100 1 100 100\n') == '1\n'
    assert solve('5 2\n4 6 8 10 14\n') == '4\n'
    assert solve('4 6\n1 2 3 10\n') == '1\n'
    assert solve('5 2\n4 6 8 10 19\n') == '4\n'
    assert solve('4 1\n5 3 1 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
