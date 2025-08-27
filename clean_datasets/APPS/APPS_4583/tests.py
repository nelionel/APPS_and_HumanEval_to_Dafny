import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1222\n') == '1+2+2+2=7\n'
    assert solve('0290\n') == '0-2+9+0=7\n'
    assert solve('3242\n') == '3+2+4-2=7\n'
    print('OK')

if __name__ == '__main__':
    main()
