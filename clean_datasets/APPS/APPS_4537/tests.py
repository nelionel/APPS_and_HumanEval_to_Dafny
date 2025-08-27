import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '4\n'
    assert solve('4 -2\n') == '6\n'
    assert solve('0 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
