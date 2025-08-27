import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 50\n6 10\n') == '2\n'
    assert solve('3 100\n14 22 40\n') == '0\n'
    assert solve('5 1000000000\n6 6 2 6 2\n') == '166666667\n'
    print('OK')

if __name__ == '__main__':
    main()
