import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '1\n'
    assert solve('5 7\n') == '24\n'
    assert solve('91 61\n') == '5400\n'
    assert solve('100 100\n') == '9801\n'
    assert solve('22 15\n') == '294\n'
    print('OK')

if __name__ == '__main__':
    main()
