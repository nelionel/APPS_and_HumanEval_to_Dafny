import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n4 1\n0 0 0 1\n3 1\n3 3 3\n11 3\n0 1 2 2 3 3 3 4 4 4 4\n5 3\n1 2 3 4 5\n9 4\n2 2 3 5 7 11 13 13 17\n10 7\n0 1 1 2 3 3 4 5 5 6\n') == '-1\n1\n2\n2\n2\n1\n'
    assert solve('1\n4 4\n1 1 1 1\n') == '1\n'
    assert solve('1\n3 2\n2 2 2\n') == '1\n'
    assert solve('1\n3 3\n1 1 1\n') == '1\n'
    assert solve('1\n2 2\n1 1\n') == '1\n'
    assert solve('1\n5 5\n1 1 1 1 1\n') == '1\n'
    assert solve('1\n5 3\n1 1 1 1 1\n') == '1\n'
    assert solve('1\n3 3\n3 3 3\n') == '1\n'
    assert solve('1\n2 2\n2 2\n') == '1\n'
    assert solve('1\n5 5\n5 5 5 5 5\n') == '1\n'
    assert solve('1\n3 2\n3 3 3\n') == '1\n'
    assert solve('1\n4 2\n1 1 1 1\n') == '1\n'
    assert solve('1\n5 2\n1 1 1 1 1\n') == '1\n'
    assert solve('1\n3 1\n1 2 2\n') == '-1\n'
    assert solve('1\n3 2\n5 5 5\n') == '1\n'
    assert solve('1\n5 2\n5 5 5 5 5\n') == '1\n'
    assert solve('1\n2 2\n3 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
