import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nooxoox\n') == 'SSSWWS\n'
    assert solve('3\noox\n') == '-1\n'
    assert solve('10\noxooxoxoox\n') == 'SSWWSSSWWS\n'
    print('OK')

if __name__ == '__main__':
    main()
