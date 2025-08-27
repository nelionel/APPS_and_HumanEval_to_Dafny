import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5 8\n1 1\n1 4\n1 5\n2 3\n3 1\n3 2\n3 4\n4 4\n') == '0\n0\n0\n2\n4\n0\n0\n0\n0\n0\n'
    assert solve('10 10 20\n1 1\n1 4\n1 9\n2 5\n3 10\n4 2\n4 7\n5 9\n6 4\n6 6\n6 7\n7 1\n7 3\n7 7\n8 1\n8 5\n8 10\n9 2\n10 4\n10 9\n') == '4\n26\n22\n10\n2\n0\n0\n0\n0\n0\n'
    assert solve('1000000000 1000000000 0\n') == '999999996000000004\n0\n0\n0\n0\n0\n0\n0\n0\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
