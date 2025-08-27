import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('NEAT\n') == 'YES\n'
    assert solve('WORD\n') == 'NO\n'
    assert solve('CODER\n') == 'NO\n'
    assert solve('APRILFOOL\n') == 'NO\n'
    assert solve('AI\n') == 'YES\n'
    assert solve('JUROR\n') == 'YES\n'
    assert solve('YES\n') == 'NO\n'
    assert solve('Q\n') == 'YES\n'
    assert solve('PUG\n') == 'YES\n'
    assert solve('SOURPUSS\n') == 'YES\n'
    assert solve('CROUP\n') == 'YES\n'
    assert solve('BURG\n') == 'YES\n'
    assert solve('DODO\n') == 'YES\n'
    assert solve('WET\n') == 'YES\n'
    assert solve('MAYFLY\n') == 'YES\n'
    assert solve('VITALIZE\n') == 'YES\n'
    assert solve('KHAKI\n') == 'YES\n'
    assert solve('WAXY\n') == 'YES\n'
    assert solve('WEEVIL\n') == 'YES\n'
    assert solve('THIAMINE\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
