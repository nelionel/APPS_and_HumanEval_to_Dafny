import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n4 2\n6 4\n') == '0\n'
    assert solve('1\n2 3\n') == '-1\n'
    assert solve('3\n1 4\n2 3\n4 4\n') == '1\n'
    assert solve('5\n5 4\n5 4\n1 5\n5 5\n3 3\n') == '1\n'
    assert solve('20\n1 3\n5 2\n5 2\n2 6\n2 4\n1 1\n1 3\n1 4\n2 6\n4 2\n5 6\n2 2\n6 2\n4 3\n2 1\n6 2\n6 5\n4 5\n2 4\n1 4\n') == '-1\n'
    assert solve('100\n2 3\n2 4\n3 3\n1 4\n5 2\n5 4\n6 6\n3 4\n1 1\n4 2\n5 1\n5 5\n5 3\n3 6\n4 1\n1 6\n1 1\n3 2\n4 5\n6 1\n6 4\n1 1\n3 4\n3 3\n2 2\n1 1\n4 4\n6 4\n3 2\n5 2\n6 4\n3 2\n3 5\n4 4\n1 4\n5 2\n3 4\n1 4\n2 2\n5 6\n3 5\n6 1\n5 5\n1 6\n6 3\n1 4\n1 5\n5 5\n4 1\n3 2\n4 1\n5 5\n5 5\n1 5\n1 2\n6 4\n1 3\n3 6\n4 3\n3 5\n6 4\n2 6\n5 5\n1 4\n2 2\n2 3\n5 1\n2 5\n1 2\n2 6\n5 5\n4 6\n1 4\n3 6\n2 3\n6 1\n6 5\n3 2\n6 4\n4 5\n4 5\n2 6\n1 3\n6 2\n1 2\n2 3\n4 3\n5 4\n3 4\n1 6\n6 6\n2 4\n4 1\n3 1\n2 6\n5 4\n1 2\n6 5\n3 6\n2 4\n') == '-1\n'
    assert solve('1\n2 4\n') == '0\n'
    assert solve('1\n1 1\n') == '-1\n'
    assert solve('1\n1 2\n') == '-1\n'
    assert solve('2\n1 1\n3 3\n') == '0\n'
    assert solve('2\n1 1\n2 2\n') == '-1\n'
    assert solve('2\n1 1\n1 2\n') == '-1\n'
    assert solve('5\n1 2\n6 6\n1 1\n3 3\n6 1\n') == '1\n'
    assert solve('5\n5 4\n2 6\n6 2\n1 4\n6 2\n') == '0\n'
    assert solve('10\n4 1\n3 2\n1 2\n2 6\n3 5\n2 1\n5 2\n4 6\n5 6\n3 1\n') == '0\n'
    assert solve('10\n6 1\n4 4\n2 6\n6 5\n3 6\n6 3\n2 4\n5 1\n1 6\n1 5\n') == '-1\n'
    assert solve('15\n1 2\n5 1\n6 4\n5 1\n1 6\n2 6\n3 1\n6 4\n3 1\n2 1\n6 4\n3 5\n6 2\n1 6\n1 1\n') == '1\n'
    assert solve('15\n3 3\n2 1\n5 4\n3 3\n5 3\n5 4\n2 5\n1 3\n3 2\n3 3\n3 5\n2 5\n4 1\n2 3\n5 4\n') == '-1\n'
    assert solve('20\n1 5\n6 4\n4 3\n6 2\n1 1\n1 5\n6 3\n2 3\n3 6\n3 6\n3 6\n2 5\n4 3\n4 6\n5 5\n4 6\n3 4\n4 2\n3 3\n5 2\n') == '0\n'
    assert solve('20\n2 1\n6 5\n3 1\n2 5\n3 5\n4 1\n1 1\n5 4\n5 1\n2 4\n1 5\n3 2\n1 2\n3 5\n5 2\n1 2\n1 3\n4 2\n2 3\n4 5\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
