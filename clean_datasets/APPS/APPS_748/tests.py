import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 1 1 2 2 2\n') == '-1\n'
    assert solve('6\n2 2 1 1 4 6\n') == '1 2 4\n1 2 6\n'
    assert solve('3\n1 2 3\n') == '-1\n'
    assert solve('3\n7 5 7\n') == '-1\n'
    assert solve('3\n1 3 4\n') == '-1\n'
    assert solve('3\n1 1 1\n') == '-1\n'
    assert solve('9\n1 3 6 6 3 1 3 1 6\n') == '1 3 6\n1 3 6\n1 3 6\n'
    assert solve('6\n1 2 4 1 3 5\n') == '-1\n'
    assert solve('3\n1 3 7\n') == '-1\n'
    assert solve('3\n1 1 1\n') == '-1\n'
    assert solve('9\n1 2 4 1 2 4 1 3 6\n') == '1 2 4\n1 2 4\n1 3 6\n'
    assert solve('12\n3 6 1 1 3 6 1 1 2 6 2 6\n') == '1 3 6\n1 3 6\n1 2 6\n1 2 6\n'
    assert solve('9\n1 1 1 4 4 4 6 2 2\n') == '-1\n'
    assert solve('9\n1 2 4 6 3 1 3 1 5\n') == '-1\n'
    assert solve('15\n2 1 2 1 3 6 1 2 1 6 1 3 4 6 4\n') == '1 2 4\n1 2 4\n1 3 6\n1 3 6\n1 2 6\n'
    assert solve('3\n2 3 6\n') == '-1\n'
    assert solve('3\n2 4 6\n') == '-1\n'
    assert solve('3\n2 5 6\n') == '-1\n'
    assert solve('3\n2 4 7\n') == '-1\n'
    assert solve('6\n1 2 3 4 5 6\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
