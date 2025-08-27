import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('700 600 780\n') == '1300\n'
    assert solve('10000 10000 10000\n') == '20000\n'
    print('OK')

if __name__ == '__main__':
    main()
