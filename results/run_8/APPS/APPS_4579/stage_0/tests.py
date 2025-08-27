import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\napple\norange\napple\n') == '2\n'
    assert solve('5\ngrape\ngrape\ngrape\ngrape\ngrape\n') == '1\n'
    assert solve('4\naaaa\na\naaa\naa\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
