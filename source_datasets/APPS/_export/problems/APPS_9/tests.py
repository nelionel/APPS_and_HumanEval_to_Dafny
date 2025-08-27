import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 2\n3 1 3 2\n1 2 2 2\n1 0 0 1\n') == '1\n'
    assert solve('3\n10 10\n1 2 1 1\n5 5 6 5\n6 4 5 4\n2 1 2 0\n') == '2\n'
    assert solve('2\n2 2\n2 1 1 1\n1 2 2 2\n1 0 0 0\n') == '-1\n'
    assert solve('1\n1 2\n1 1 1 2\n0 0 0 0\n') == '1\n'
    assert solve('1\n2 1\n2 1 1 1\n0 0 0 0\n') == '1\n'
    assert solve('1\n1000 1000\n63 902 63 901\n0 0 0 0\n') == '1\n'
    assert solve('6\n10 10\n3 6 3 7\n4 9 5 9\n5 4 5 3\n7 1 8 1\n9 10 8 10\n7 7 7 8\n0 5 2 3\n') == '1\n'
    assert solve('2\n4 4\n3 1 3 2\n2 2 2 1\n0 0 0 0\n') == '-1\n'
    assert solve('2\n2 2\n1 1 1 2\n2 1 2 2\n0 1 1 1\n') == '1\n'
    assert solve('2\n2 2\n1 1 1 2\n2 1 2 2\n1 0 1 1\n') == '2\n'
    assert solve('2\n2 2\n1 1 1 2\n2 1 2 2\n0 1 1 0\n') == '-1\n'
    assert solve('1\n1 2\n1 2 1 1\n0 0 0 0\n') == '1\n'
    assert solve('1\n1 3\n1 2 1 3\n0 0 0 0\n') == '1\n'
    assert solve('1\n1 4\n1 2 1 1\n0 0 0 0\n') == '1\n'
    assert solve('1\n1 5\n1 4 1 3\n0 0 0 0\n') == '1\n'
    assert solve('1\n1 6\n1 6 1 5\n0 0 0 0\n') == '1\n'
    assert solve('1\n1 7\n1 6 1 7\n0 0 0 0\n') == '1\n'
    assert solve('1\n2 1\n2 1 1 1\n0 0 0 0\n') == '1\n'
    assert solve('1\n2 2\n2 2 2 1\n0 0 0 0\n') == '1\n'
    assert solve('1\n2 3\n1 2 1 1\n0 0 0 0\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
