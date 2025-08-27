import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 100 100\n10 1000 100\n') == '900\n'
    assert solve('3 100 1000\n10 100 100\n') == '900\n'
    assert solve('5 1 1\n1 1 1 1 1\n') == '0\n'
    assert solve('1 1 1\n1000000000\n') == '999999999\n'
    print('OK')

if __name__ == '__main__':
    main()
