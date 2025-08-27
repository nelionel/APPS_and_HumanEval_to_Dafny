import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4 3\n5 1 2 1\n4 10\n11 9 11 9\n2 5\n4 3\n3 7\n9 4 9\n') == '2\n4\n0\n3\n'
    assert solve('1\n1 2\n13\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
