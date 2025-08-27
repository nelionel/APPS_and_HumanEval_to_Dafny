import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('pot\ntop\n') == 'YES\n'
    assert solve('tab\nbet\n') == 'NO\n'
    assert solve('eye\neel\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
