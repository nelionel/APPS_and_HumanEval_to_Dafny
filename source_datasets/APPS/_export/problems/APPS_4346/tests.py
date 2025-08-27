import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n10 2 3 7\n100 51 51 51\n1234 1 100 199\n1000000000 1 1 1000000000\n') == '3\n0\n1134\n0\n'
    assert solve('3\n1 1 1 1\n2 3 1 2\n4 4 3 4\n') == '0\n0\n0\n'
    assert solve('1\n8 5 1 5\n') == '0\n'
    assert solve('1\n2 5 1 1\n') == '0\n'
    assert solve('1\n100 2 61 62\n') == '49\n'
    assert solve('1\n10 1 9 10\n') == '8\n'
    assert solve('1\n3 4 3 3\n') == '0\n'
    assert solve('10\n10 1 1 1\n10 1 1 2\n10 1 1 3\n10 1 1 4\n10 1 1 5\n10 1 1 6\n10 1 1 7\n10 1 1 8\n10 1 1 9\n10 1 1 10\n') == '9\n8\n7\n6\n5\n4\n3\n2\n1\n0\n'
    assert solve('10\n10 2 1 1\n10 2 1 2\n10 2 1 3\n10 2 1 4\n10 2 1 5\n10 2 1 6\n10 2 1 7\n10 2 1 8\n10 2 1 9\n10 2 1 10\n') == '5\n4\n4\n3\n3\n2\n2\n1\n1\n0\n'
    assert solve('1\n12599 3 1 2\n') == '4199\n'
    print('OK')

if __name__ == '__main__':
    main()
