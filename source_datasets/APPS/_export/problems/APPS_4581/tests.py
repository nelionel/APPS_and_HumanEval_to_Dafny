import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('oxo\n') == '900\n'
    assert solve('ooo\n') == '1000\n'
    assert solve('xxx\n') == '700\n'
    print('OK')

if __name__ == '__main__':
    main()
