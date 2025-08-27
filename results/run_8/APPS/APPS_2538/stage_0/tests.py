import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5 3 4\n2 1 0\n3 5 5\n4 10 6\n') == '3\n1\n2\n0\n'
    assert solve('5\n1 1 100000000\n100000000 100000000 100000000\n100000000 1 100000000\n1 100000000 100000000\n100000000 100000000 1\n') == '50000000\n50000000\n100000000\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
