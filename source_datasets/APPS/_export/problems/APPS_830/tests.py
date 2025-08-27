import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n5 8 5\n') == '0 2\n2 1\n2 3\n'
    assert solve('3 4\n2 2 4\n') == '1 4\n3 1\n1 2\n2 1\n1 2\n'
    assert solve('5 3\n8 3 2 6 3\n') == '3 3\n1 3\n1 2\n1 3\n'
    assert solve('4 6\n1 10 8 2\n') == '2 6\n2 1\n2 1\n2 4\n3 1\n2 4\n3 1\n'
    assert solve('5 3\n2 2 2 2 2\n') == '0 0\n'
    assert solve('1 1\n1\n') == '0 0\n'
    assert solve('1 1\n10000\n') == '0 0\n'
    assert solve('1 1\n1238\n') == '0 0\n'
    assert solve('1 998\n13\n') == '0 0\n'
    assert solve('1 1000\n2153\n') == '0 0\n'
    assert solve('2 1\n13 13\n') == '0 0\n'
    assert solve('2 2\n27 29\n') == '0 1\n2 1\n'
    assert solve('2 1\n27 29\n') == '0 1\n2 1\n'
    assert solve('2 1\n37 41\n') == '2 1\n2 1\n'
    assert solve('2 2\n37 41\n') == '0 2\n2 1\n2 1\n'
    assert solve('5 1000\n10000 10000 10000 10000 10000\n') == '0 0\n'
    assert solve('5 17\n10000 1 10000 1 10000\n') == '9986 17\n1 2\n3 4\n5 2\n1 4\n3 2\n5 4\n1 2\n3 4\n5 2\n1 4\n3 2\n5 4\n1 2\n3 4\n5 2\n1 4\n3 2\n'
    assert solve('8 4\n9 8 7 5 6 8 10 12\n') == '2 4\n8 4\n8 4\n7 5\n8 3\n'
    assert solve('7 23\n1 1 1 1 1 1 1\n') == '0 0\n'
    assert solve('11 20\n10 12 14 7 9 11 13 15 5 7 88\n') == '57 20\n11 9\n11 9\n11 4\n11 9\n11 10\n11 4\n11 9\n11 10\n11 4\n11 5\n11 9\n11 10\n11 1\n11 4\n11 5\n11 9\n11 10\n11 1\n11 4\n11 5\n'
    print('OK')

if __name__ == '__main__':
    main()
