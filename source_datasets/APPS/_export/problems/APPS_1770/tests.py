import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10 4 5 2\n5 1 3 4\n20 4 19 3\n') == '4\n-1\n5\n'
    assert solve('1\n12345 1 1 2\n') == '0\n'
    assert solve('1\n999999999 3 4 5\n') == '399999999\n'
    assert solve('1\n400000001 2 200000001 2\n') == '100000001\n'
    assert solve('1\n1000000000 3 1000000000 2\n') == '499999999\n'
    assert solve('1\n1000000000 2 89 5\n') == '-1\n'
    assert solve('1\n1000000000 5 999999999 1\n') == '999999994\n'
    assert solve('5\n20 10 2 9\n1000000000 2 89 4\n1000000000 2 89 8\n1000000000 89 1 1000000000\n1000000000 1000000000 2 3\n') == '4\n23\n12\n1\n-1\n'
    assert solve('1\n1000000000 1 1000000000 2\n') == '500000000\n'
    assert solve('1\n1010 1010 1010 1010\n') == '0\n'
    assert solve('1\n11 11 11 11\n') == '0\n'
    assert solve('1\n123 123 123 123\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
