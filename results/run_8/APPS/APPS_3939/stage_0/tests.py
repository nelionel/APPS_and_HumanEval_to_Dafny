import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 3\n1 5 2 6 1\n1 6\n6\n3 2\n1 2 3\n4 3\n3 1 2 3\n10 3\n1 2 3 4 5 6 7 8 9 10\n') == 'no\nyes\nyes\nno\nyes\n'
    assert solve('2\n1 1\n1000000000\n3 1000000000\n1000000000 996 251\n') == 'no\nno\n'
    assert solve('1\n7 2\n5 5 1 1 2 1 1\n') == 'yes\n'
    assert solve('1\n10 2\n1 1 2 1 1 1 1 5 1 5\n') == 'yes\n'
    assert solve('1\n10 10\n10 1 1 1 1 1 1 11 1 11\n') == 'yes\n'
    assert solve('1\n9 3\n3 1 1 1 1 1 4 1 4\n') == 'yes\n'
    assert solve('1\n7 3\n3 2 2 2 4 2 4\n') == 'yes\n'
    assert solve('1\n9 5\n6 4 6 1 1 1 1 1 5\n') == 'yes\n'
    assert solve('1\n6 3\n3 1 1 6 1 6\n') == 'yes\n'
    assert solve('1\n6 3\n4 1 4 1 1 3\n') == 'yes\n'
    assert solve('1\n7 2\n2 1 1 1 3 1 3\n') == 'yes\n'
    assert solve('1\n5 2\n2 1 5 1 1\n') == 'yes\n'
    assert solve('1\n7 3\n4 1 4 1 1 1 3\n') == 'yes\n'
    assert solve('1\n7 3\n3 1 1 1 4 1 4\n') == 'yes\n'
    assert solve('1\n6 2\n3 1 3 1 1 2\n') == 'yes\n'
    assert solve('1\n6 3\n5 1 5 2 2 3\n') == 'yes\n'
    assert solve('1\n7 2\n3 3 1 1 2 1 1\n') == 'yes\n'
    assert solve('1\n14 3\n1 1 10 1 13 1 1 1 1 1 3 1 1 3\n') == 'yes\n'
    assert solve('1\n7 10\n15 1 15 1 1 1 10\n') == 'yes\n'
    assert solve('1\n10 2\n2 1 1 1 1 1 1 1 3 3\n') == 'yes\n'
    print('OK')

if __name__ == '__main__':
    main()
