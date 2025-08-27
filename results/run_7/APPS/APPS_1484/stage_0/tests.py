import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n-1 -1\n') == '9\n'
    assert solve('5 2\n1 -1 -1 1 2\n') == '0\n'
    assert solve('5 3\n1 -1 -1 1 2\n') == '2\n'
    assert solve('4 200000\n-1 -1 12345 -1\n') == '735945883\n'
    assert solve('9 3\n-1 -1 -1 -1 1 2 3 -1 -1\n') == '64\n'
    assert solve('10 5\n4 -1 -1 1 -1 -1 -1 2 -1 -1\n') == '12288\n'
    assert solve('10 8\n-1 3 5 2 4 -1 -1 1 -1 -1\n') == '14406\n'
    assert solve('10 11\n-1 11 -1 -1 -1 -1 10 -1 -1 -1\n') == '100000000\n'
    assert solve('10 14\n-1 9 11 11 -1 -1 -1 -1 -1 -1\n') == '62748517\n'
    assert solve('10 2\n-1 -1 -1 -1 -1 -1 -1 1 1 -1\n') == '1\n'
    assert solve('10 5\n1 -1 -1 -1 5 -1 1 -1 -1 -1\n') == '15360\n'
    assert solve('10 8\n4 8 -1 -1 -1 2 -1 4 -1 -1\n') == '100842\n'
    assert solve('10 11\n11 8 -1 8 -1 3 -1 -1 3 -1\n') == '0\n'
    assert solve('10 14\n-1 -1 6 -1 -1 -1 9 -1 -1 -1\n') == '810903912\n'
    assert solve('10 2\n-1 -1 -1 2 2 1 -1 -1 -1 -1\n') == '1\n'
    assert solve('2 3\n3 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
