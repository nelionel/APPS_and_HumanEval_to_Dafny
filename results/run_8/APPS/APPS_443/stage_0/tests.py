import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 1\n') == '1\n1\n'
    assert solve('2\n5 5\n') == '-1\n'
    assert solve('1\n10\n') == '-1\n'
    assert solve('1\n1\n') == '-1\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n') == '1\n1\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 9\n') == '1\n1\n'
    assert solve('10\n26 723 970 13 422 968 875 329 234 983\n') == '1\n4\n'
    assert solve('3\n3 2 1\n') == '1\n3\n'
    assert solve('10\n1000 1000 1000 1000 1000 1000 1000 1000 1000 1000\n') == '1\n1\n'
    assert solve('10\n1 9 7 6 2 4 7 8 1 3\n') == '1\n1\n'
    assert solve('2\n9 6\n') == '1\n2\n'
    assert solve('2\n89 7\n') == '1\n2\n'
    assert solve('2\n101 807\n') == '1\n1\n'
    assert solve('5\n8 7 4 8 3\n') == '1\n5\n'
    assert solve('5\n55 62 70 100 90\n') == '1\n1\n'
    assert solve('5\n850 840 521 42 169\n') == '1\n4\n'
    assert solve('6\n7 1 4 1 6 1\n') == '1\n2\n'
    assert solve('6\n36 80 38 88 79 69\n') == '1\n1\n'
    assert solve('6\n108 318 583 10 344 396\n') == '1\n4\n'
    assert solve('9\n10 9 10 10 8 3 5 10 2\n') == '1\n9\n'
    print('OK')

if __name__ == '__main__':
    main()
