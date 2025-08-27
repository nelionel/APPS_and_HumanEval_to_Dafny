import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('100 17\n') == '83\n'
    assert solve('48 58\n') == '0\n'
    assert solve('1000000000 1000000000\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
