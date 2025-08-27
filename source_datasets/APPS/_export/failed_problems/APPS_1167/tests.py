import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n7 5 4 5 8\n7 5 4 5 2\n20 53 45 26 4\n') == '7 1\n-1\n1 3\n'
    assert solve('8\n80 72 20 12 10\n81 72 20 12 11\n80 73 20 12 11\n81 73 20 12 12\n80 73 20 12 10\n3 99 5 1 100\n99 1 1 4 100\n53 37 13 3 17\n') == '4 6\n5 6\n4 7\n5 7\n-1\n1 99\n99 1\n-1\n'
    assert solve('1\n2 5 4 2 2\n') == '-1\n'
    assert solve('1\n5 4 6 1 5\n') == '1 4\n'
    assert solve('1\n2 2 2 3 2\n') == '1 1\n'
    assert solve('1\n1 6 3 2 3\n') == '-1\n'
    assert solve('1\n1 1 6 7 2\n') == '1 1\n'
    assert solve('1\n1 1 1 7 2\n') == '1 1\n'
    assert solve('1\n1 2 5 2 2\n') == '1 1\n'
    assert solve('1\n3 99 5 1 100\n') == '1 99\n'
    assert solve('1\n7 4 5 1 5\n') == '-1\n'
    assert solve('1\n99 1 1 4 100\n') == '99 1\n'
    assert solve('1\n99 6 1 8 100\n') == '99 1\n'
    assert solve('1\n7 2 3 2 3\n') == '-1\n'
    assert solve('1\n3 99 6 1 100\n') == '1 99\n'
    assert solve('1\n4 1 7 1 2\n') == '1 1\n'
    assert solve('1\n1 1 1 6 2\n') == '1 1\n'
    assert solve('1\n2 1 3 8 2\n') == '1 1\n'
    assert solve('1\n3 1 3 1 7\n') == '6 1\n'
    assert solve('1\n1 1 1 1 2\n') == '1 1\n'
    print('OK')

if __name__ == '__main__':
    main()
