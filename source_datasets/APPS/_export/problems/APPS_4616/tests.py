import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('internationalization\n') == 'i18n\n'
    assert solve('smiles\n') == 's4s\n'
    assert solve('xyz\n') == 'x1z\n'
    print('OK')

if __name__ == '__main__':
    main()
