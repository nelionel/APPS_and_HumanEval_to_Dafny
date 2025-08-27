import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1500 2000 1600 3 2\n') == '7900\n'
    assert solve('1500 2000 1900 3 2\n') == '8500\n'
    assert solve('1500 2000 500 90000 100000\n') == '100000000\n'
    print('OK')

if __name__ == '__main__':
    main()
