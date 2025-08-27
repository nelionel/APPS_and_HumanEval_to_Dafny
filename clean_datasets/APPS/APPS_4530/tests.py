import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n7\n4 2 4 1 4 3 4\n5\n2 1 5 4 3\n1\n1\n4\n1 1 1 3\n') == '3\n1\n0\n2\n'
    assert solve('1\n9\n1 2 2 3 3 9 9 9 9\n') == '3\n'
    assert solve('5\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n') == '0\n0\n0\n0\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
