import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n8 1\n6 2\n9 3\n1 1\n2 2\n1 3\n4 3\n2 1\n1 2\n') == '6\n2\n6\n'
    assert solve('2 2\n4208 1234\n3056 5678\n1 2020\n2 2020\n') == '3056\n4208\n'
    print('OK')

if __name__ == '__main__':
    main()
