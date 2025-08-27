import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5\n1 4 3 7 10\n3\n1 1 1\n4\n6 2 5 3\n2\n2 4\n1\n1\n') == '1\n3\n2\n0\n0\n'
    assert solve('1\n1\n1000000000\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
