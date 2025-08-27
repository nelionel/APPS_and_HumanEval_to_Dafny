import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 7 5\n') == '7\n'
    assert solve('1 1 7\n') == '7\n'
    assert solve('-100 100 100\n') == '-100\n'
    print('OK')

if __name__ == '__main__':
    main()
