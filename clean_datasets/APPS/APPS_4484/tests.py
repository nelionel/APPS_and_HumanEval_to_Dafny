import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '8\n'
    assert solve('3 2\n') == '12\n'
    assert solve('1 8\n') == '0\n'
    assert solve('100000 100000\n') == '530123477\n'
    print('OK')

if __name__ == '__main__':
    main()
