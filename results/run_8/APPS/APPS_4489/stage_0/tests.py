import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\napple\norange\napple\n1\ngrape\n') == '2\n'
    assert solve('3\napple\norange\napple\n5\napple\napple\napple\napple\napple\n') == '1\n'
    assert solve('1\nvoldemort\n10\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\nvoldemort\n') == '0\n'
    assert solve('6\nred\nred\nblue\nyellow\nyellow\nred\n5\nred\nred\nyellow\ngreen\nblue\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
