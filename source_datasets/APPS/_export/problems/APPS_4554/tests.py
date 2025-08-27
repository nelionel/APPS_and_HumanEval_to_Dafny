import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 6\n') == '1\n'
    assert solve('3 1 3\n') == '0\n'
    assert solve('5 10 1\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
