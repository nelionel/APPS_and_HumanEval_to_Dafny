import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5 4 4 4\n5 5 4 5\n') == '1\n'
    assert solve('6\n1 1 1 1 1 1\n5 5 5 5 5 5\n') == '3\n'
    assert solve('1\n5\n3\n') == '-1\n'
    assert solve('9\n3 2 5 5 2 3 3 3 2\n4 1 4 1 1 2 4 4 1\n') == '4\n'
    assert solve('1\n1\n2\n') == '-1\n'
    assert solve('1\n1\n1\n') == '0\n'
    assert solve('8\n1 1 2 2 3 3 4 4\n4 4 5 5 1 1 1 1\n') == '2\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n2 2 2 2 2 2 2 2 2 2\n') == '5\n'
    assert solve('100\n5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5\n5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5\n') == '0\n'
    assert solve('2\n1 1\n1 1\n') == '0\n'
    assert solve('2\n1 2\n1 1\n') == '-1\n'
    assert solve('2\n2 2\n1 1\n') == '1\n'
    assert solve('2\n1 2\n2 1\n') == '0\n'
    assert solve('2\n1 1\n2 2\n') == '1\n'
    assert solve('5\n5 5 5 5 5\n5 5 5 5 5\n') == '0\n'
    assert solve('5\n5 5 5 3 5\n5 3 5 5 5\n') == '0\n'
    assert solve('5\n2 3 2 3 3\n2 3 2 2 2\n') == '1\n'
    assert solve('5\n4 4 1 4 2\n1 2 4 2 2\n') == '1\n'
    assert solve('50\n4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4\n4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4\n') == '0\n'
    assert solve('50\n1 3 1 3 3 3 1 3 3 3 3 1 1 1 3 3 3 1 3 1 1 1 3 1 3 1 3 3 3 1 3 1 1 3 3 3 1 1 1 1 3 3 1 1 1 3 3 1 1 1\n1 3 1 3 3 1 1 3 1 3 3 1 1 1 1 3 3 1 3 1 1 3 1 1 3 1 1 1 1 3 3 1 3 3 3 3 1 3 3 3 3 3 1 1 3 3 1 1 3 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
