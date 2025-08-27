import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3\n10000\n9000\n') == '48000\n'
    assert solve('2\n3\n10000\n9000\n') == '20000\n'
    print('OK')

if __name__ == '__main__':
    main()
