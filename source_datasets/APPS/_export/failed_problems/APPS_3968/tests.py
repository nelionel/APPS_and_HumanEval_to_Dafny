import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 1\n1 1\n5 10\n1 3\n11 14\n5 5\n10 10\n3 6\n6 12\n7 7\n4 11\n') == '1 4 5 6 7 8 9\n'
    assert solve('5 1\n1 1\n3 3\n2 3\n1 2\n3 4\n4 5\n') == '1 2 4\n'
    assert solve('5 1\n1 1\n3 3\n3 3\n4 4\n4 4\n5 5\n') == '1 2\n'
    assert solve('1 1\n1 1\n0 1000000000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
