import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '25'
    assert solve('7\n') == '25'
    assert solve('1000000000000000000\n') == '25'
    assert solve('2000000000000000000\n') == '25'
    assert solve('987654321012345678\n') == '25'
    print('OK')

if __name__ == '__main__':
    main()
