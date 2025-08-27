import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 0\n3 1\n3 4\n') == '2\n'
    assert solve('3\n0 0\n0 0\n0 0\n') == '1\n'
    assert solve('1\n5 4\n') == '5\n'
    assert solve('4\n0 0\n2 2\n6 5\n7 7\n') == '8\n'
    assert solve('1\n1000000000 0\n') == '1\n'
    assert solve('1\n1000000000 1000000000\n') == '1000000001\n'
    assert solve('2\n500000000 500000000\n500000000 1000000000\n') == '500000001\n'
    assert solve('1\n0 0\n') == '1\n'
    assert solve('11\n0 100000000\n200000000 100000000\n200000000 300000000\n400000000 300000000\n400000000 500000000\n600000000 500000000\n600000000 700000000\n800000000 700000000\n800000000 900000000\n1000000000 900000000\n1000000000 1000000000\n') == '11\n'
    assert solve('5\n0 0\n1 1\n2 4\n5 7\n9 9\n') == '8\n'
    assert solve('6\n5 5\n6 5\n6 8\n6 8\n8 8\n8 9\n') == '8\n'
    assert solve('7\n0 0\n0 0\n0 0\n2 1\n2 2\n6 7\n7 7\n') == '8\n'
    assert solve('8\n0 0\n2 1\n3 3\n3 5\n5 7\n7 7\n9 9\n9 9\n') == '8\n'
    assert solve('9\n0 0\n0 0\n1 2\n1 2\n2 4\n3 4\n7 8\n7 8\n8 9\n') == '8\n'
    assert solve('10\n0 0\n0 1\n2 1\n2 3\n4 3\n5 4\n5 4\n5 5\n5 6\n7 8\n') == '8\n'
    assert solve('1\n9 8\n') == '9\n'
    assert solve('2\n3 5\n9 9\n') == '9\n'
    assert solve('3\n0 0\n4 4\n8 8\n') == '9\n'
    assert solve('4\n1 1\n6 5\n6 5\n8 9\n') == '9\n'
    assert solve('5\n0 1\n3 2\n3 3\n5 4\n9 8\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
