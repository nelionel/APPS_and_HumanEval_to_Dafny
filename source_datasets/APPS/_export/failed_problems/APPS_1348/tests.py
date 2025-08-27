import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n0 1 1\n') == '2\n1 2\n1 3\n'
    assert solve('4 2\n2 0 1 3\n') == '3\n1 3\n1 4\n2 3\n'
    assert solve('3 1\n0 0 0\n') == '-1\n'
    assert solve('5 3\n0 2 1 2 1\n') == '4\n1 3\n1 5\n2 5\n4 5\n'
    assert solve('7 3\n2 2 0 1 3 2 1\n') == '6\n1 7\n2 7\n3 4\n3 7\n4 6\n5 6\n'
    assert solve('9 4\n2 1 1 3 1 2 2 1 0\n') == '8\n1 8\n2 9\n3 9\n4 7\n5 9\n6 8\n7 8\n8 9\n'
    assert solve('3 1\n0 1 2\n') == '-1\n'
    assert solve('2 1\n1 0\n') == '1\n1 2\n'
    assert solve('2 1\n1 1\n') == '-1\n'
    assert solve('2 1\n0 0\n') == '-1\n'
    assert solve('4 2\n0 1 0 1\n') == '-1\n'
    assert solve('5 3\n3 1 4 2 1\n') == '-1\n'
    assert solve('5 4\n1 2 2 2 3\n') == '-1\n'
    assert solve('4 3\n1 1 1 2\n') == '-1\n'
    assert solve('4 3\n1 2 2 3\n') == '-1\n'
    assert solve('4 3\n1 2 3 3\n') == '-1\n'
    assert solve('7 6\n1 1 2 2 3 3 3\n') == '-1\n'
    assert solve('10 5\n0 1 1 1 1 1 1 2 2 2\n') == '-1\n'
    assert solve('5 4\n0 1 1 1 4\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
