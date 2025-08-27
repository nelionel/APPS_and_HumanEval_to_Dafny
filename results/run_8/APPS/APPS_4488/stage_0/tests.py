import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('36\n24\n') == 'GREATER\n'
    assert solve('850\n3777\n') == 'LESS\n'
    assert solve('9720246\n22516266\n') == 'LESS\n'
    assert solve('123456789012345678901234567890\n234567890123456789012345678901\n') == 'LESS\n'
    print('OK')

if __name__ == '__main__':
    main()
