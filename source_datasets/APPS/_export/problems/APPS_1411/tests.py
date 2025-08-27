import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 12\n3 5 7\n4 6 7\n5 9 5\n') == '84\n'
    assert solve('6 10\n7 4 7\n5 8 8\n12 5 8\n6 11 6\n3 3 7\n5 9 6\n') == '314\n'
    assert solve('1 100\n97065 97644 98402\n') == '9551390130\n'
    assert solve('1 100000\n1 82372 5587\n') == '82372\n'
    assert solve('25 6\n1 10 5\n1 8 4\n1 8 2\n4 8 9\n3 2 8\n1 9 5\n2 10 10\n3 9 6\n3 5 4\n2 7 8\n2 3 2\n2 6 8\n3 7 8\n4 3 7\n1 8 1\n3 6 4\n3 2 8\n2 2 1\n4 8 8\n4 8 4\n3 10 2\n3 6 6\n2 2 5\n1 6 2\n4 1 5\n') == '449\n'
    assert solve('3 10\n10 3 4\n5 1 100\n5 100 1\n') == '1035\n'
    assert solve('3 3\n6 5 6\n2 5 4\n2 4 5\n') == '56\n'
    assert solve('3 5\n6 4 5\n6 5 5\n8 7 5\n') == '116\n'
    assert solve('3 5\n2 7 4\n6 5 9\n6 5 6\n') == '102\n'
    assert solve('2 100000\n50000 1 100000\n50000 100000 1\n') == '5000050000\n'
    assert solve('2 9\n6 1 7\n6 7 1\n') == '84\n'
    assert solve('10 8\n7 1 4\n4 8 9\n3 4 10\n5 5 9\n1 5 6\n1 8 5\n5 7 4\n5 4 6\n10 5 7\n9 7 3\n') == '351\n'
    assert solve('2 10\n7 2 1\n7 1 2\n') == '28\n'
    assert solve('2 3\n5 10 5\n5 5 10\n') == '100\n'
    assert solve('2 3\n5 5 10\n5 10 5\n') == '100\n'
    assert solve('2 3\n2 10 1\n2 1 10\n') == '40\n'
    assert solve('2 10\n9 1 2\n9 2 1\n') == '36\n'
    assert solve('3 4\n2 1 10\n1 2 1\n1 3 1\n') == '22\n'
    print('OK')

if __name__ == '__main__':
    main()
