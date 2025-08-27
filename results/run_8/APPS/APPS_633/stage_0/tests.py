import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 6\n') == 'Possible\n1 2\n2 3\n3 4\n4 5\n1 3\n1 4\n'
    assert solve('6 12\n') == 'Impossible\n'
    assert solve('10 31\n') == 'Possible\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n1 3\n1 4\n1 5\n2 5\n3 5\n1 6\n1 7\n2 7\n3 7\n4 7\n5 7\n1 8\n3 8\n5 8\n1 9\n2 9\n4 9\n5 9\n7 9\n1 10\n3 10\n7 10\n'
    assert solve('1 1\n') == 'Impossible\n'
    assert solve('2 1\n') == 'Possible\n1 2\n'
    assert solve('100000 1\n') == 'Impossible\n'
    assert solve('572 99644\n') == 'Impossible\n'
    assert solve('571 99404\n') == 'Impossible\n'
    assert solve('100 3044\n') == 'Impossible\n'
    assert solve('10 32\n') == 'Impossible\n'
    assert solve('100000 99998\n') == 'Impossible\n'
    assert solve('530 100000\n') == 'Impossible\n'
    assert solve('2 2\n') == 'Impossible\n'
    assert solve('3 2\n') == 'Possible\n1 2\n2 3\n'
    assert solve('1 1\n') == 'Impossible\n'
    assert solve('1 2\n') == 'Impossible\n'
    assert solve('1 3\n') == 'Impossible\n'
    assert solve('1 4\n') == 'Impossible\n'
    assert solve('1 5\n') == 'Impossible\n'
    assert solve('2 1\n') == 'Possible\n1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
