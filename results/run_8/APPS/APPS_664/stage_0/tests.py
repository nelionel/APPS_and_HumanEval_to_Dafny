import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2 1\n') == '1\n'
    assert solve('3\n1 3 2\n') == '-1\n'
    assert solve('2\n1 2\n') == '0\n'
    assert solve('6\n3 4 5 6 3 2\n') == '-1\n'
    assert solve('3\n1 2 1\n') == '1\n'
    assert solve('5\n1 1 2 1 1\n') == '2\n'
    assert solve('4\n5 4 5 4\n') == '-1\n'
    assert solve('7\n3 4 5 5 5 1 2\n') == '2\n'
    assert solve('5\n2 2 1 2 2\n') == '3\n'
    assert solve('5\n5 4 1 2 3\n') == '-1\n'
    assert solve('4\n6 1 2 7\n') == '-1\n'
    assert solve('5\n4 5 6 2 3\n') == '2\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('4\n1 2 2 1\n') == '1\n'
    assert solve('9\n4 5 6 7 1 2 3 4 10\n') == '-1\n'
    assert solve('7\n2 3 4 1 2 3 4\n') == '-1\n'
    assert solve('6\n1 2 1 2 1 2\n') == '-1\n'
    assert solve('3\n3 2 1\n') == '-1\n'
    assert solve('4\n1 4 4 1\n') == '1\n'
    assert solve('5\n1 2 1 1 1\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
