import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abcabab\nab\n') == '3\n'
    assert solve('aa\naaaaaaa\n') == '-1\n'
    assert solve('aba\nbaaab\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
