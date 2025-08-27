import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 4 4 7 4 1\n') == '3\n'
    assert solve('5\n2 2 5 2 5\n') == '3\n'
    assert solve('4\n1 3 3 7\n') == '-1\n'
    assert solve('2\n2 8\n') == '3\n'
    assert solve('1\n100\n') == '0\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('100\n49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100 49 49 49 100 2 100\n') == '-1\n'
    assert solve('5\n1 2 2 1 1\n') == '1\n'
    assert solve('3\n1 2 4\n') == '-1\n'
    assert solve('3\n1 3 4\n') == '-1\n'
    assert solve('100\n1 1 1 100 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '99\n'
    assert solve('3\n2 6 6\n') == '2\n'
    assert solve('5\n2 4 6 8 10\n') == '-1\n'
    assert solve('5\n1 1 1 1 1\n') == '0\n'
    assert solve('3\n2 3 4\n') == '1\n'
    assert solve('4\n2 3 6 9\n') == '-1\n'
    assert solve('4\n4 2 6 6\n') == '2\n'
    assert solve('5\n1 2 3 4 5\n') == '-1\n'
    assert solve('4\n1 4 7 10\n') == '-1\n'
    assert solve('4\n2 2 10 10\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
