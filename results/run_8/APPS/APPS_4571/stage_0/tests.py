import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '3800\n'
    assert solve('10 2\n') == '18400\n'
    assert solve('100 5\n') == '608000\n'
    print('OK')

if __name__ == '__main__':
    main()
