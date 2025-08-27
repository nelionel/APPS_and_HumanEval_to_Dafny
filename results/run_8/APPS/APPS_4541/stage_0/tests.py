import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('a\n') == 'vowel\n'
    assert solve('z\n') == 'consonant\n'
    assert solve('s\n') == 'consonant\n'
    print('OK')

if __name__ == '__main__':
    main()
