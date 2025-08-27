import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('needed\n') == '2 5\n'
    assert solve('atcoder\n') == '-1 -1\n'
    print('OK')

if __name__ == '__main__':
    main()
