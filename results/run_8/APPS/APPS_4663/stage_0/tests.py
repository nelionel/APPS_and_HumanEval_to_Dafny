import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n9587456281\n1252478965') == 'YES\nNO'
    assert solve('3\n8F54698745\n9898959398\n879546242') == 'NO\nYES\nNO'
    print('OK')

if __name__ == '__main__':
    main()
