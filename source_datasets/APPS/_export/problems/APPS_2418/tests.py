import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 -1 7 3\n2\n2 4 -3\n3 4 2\n') == '5\n5\n6\n'
    assert solve('6\n-9 -10 -9 -6 -5 4\n3\n2 6 -9\n1 2 -10\n4 6 -3\n') == '3\n3\n3\n1\n'
    assert solve('1\n0\n2\n1 1 -1\n1 1 -1\n') == '0\n0\n-1\n'
    print('OK')

if __name__ == '__main__':
    main()
