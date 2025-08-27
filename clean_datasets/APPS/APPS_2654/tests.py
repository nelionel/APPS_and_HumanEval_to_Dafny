import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 2\n2 3\n') == '3\n'
    assert solve('3\n100 100\n10 10000\n1 1000000000\n') == '9991\n'
    print('OK')

if __name__ == '__main__':
    main()
