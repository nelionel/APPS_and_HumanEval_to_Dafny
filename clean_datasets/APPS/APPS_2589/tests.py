import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 3\n1 2 3\n3 4\n1 2 3\n2 2\n0 6\n') == '2\n3\n-1\n'
    assert solve('5\n1 3\n9\n1 4\n7\n1 1\n0\n5 10000\n10000 5000 5000 10000 0\n8 2\n0 1 0 1 0 1 0 1\n') == '-1\n1\n-1\n3\n7\n'
    print('OK')

if __name__ == '__main__':
    main()
