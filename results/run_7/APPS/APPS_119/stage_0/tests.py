import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 10\n2 9\n3 9\n2 3\n2 9\n') == '2 1\n'
    assert solve('3\n1 5\n2 6\n6 20\n') == '-1 -1\n'
    assert solve('1\n1 1000000000\n') == '-1 -1\n'
    assert solve('2\n1 1000000000\n1 1000000000\n') == '2 1\n'
    assert solve('2\n1 1000000000\n500000000 500000000\n') == '2 1\n'
    assert solve('2\n1 10\n2 10\n') == '2 1\n'
    assert solve('2\n10 20\n10 11\n') == '2 1\n'
    assert solve('3\n1 10\n10 20\n9 11\n') == '-1 -1\n'
    assert solve('3\n1 1\n2 3\n2 2\n') == '3 2\n'
    assert solve('4\n1 10\n2 11\n3 10000000\n3 100000000\n') == '3 4\n'
    assert solve('2\n3 7\n3 9\n') == '1 2\n'
    assert solve('3\n1 2\n2 3\n1 2\n') == '3 1\n'
    assert solve('3\n5 6\n4 7\n3 8\n') == '2 3\n'
    assert solve('3\n2 9\n1 7\n2 8\n') == '3 1\n'
    assert solve('2\n1 4\n1 5\n') == '1 2\n'
    assert solve('3\n1 2\n1 3\n4 4\n') == '1 2\n'
    assert solve('3\n1 2\n1 3\n67 1234567\n') == '1 2\n'
    assert solve('2\n1 1\n1 1\n') == '2 1\n'
    assert solve('3\n1 5\n4 7\n3 9\n') == '2 3\n'
    assert solve('2\n1 1\n1 10\n') == '1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
