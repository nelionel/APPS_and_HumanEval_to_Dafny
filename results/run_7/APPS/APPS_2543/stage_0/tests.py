import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 6 3\n1 2 3 4 5\n1 2 3 4 5 6\n1 1 10\n1 1 -9\n1 5 -1\n') == '0\n9\n0\n0\n'
    assert solve('1 1 1\n937982044\n179683049\n1 1 821220804\n') == '758298995\n1579519799\n'
    print('OK')

if __name__ == '__main__':
    main()
