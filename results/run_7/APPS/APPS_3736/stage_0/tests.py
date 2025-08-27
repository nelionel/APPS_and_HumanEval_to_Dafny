import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AHA\n') == 'YES\n'
    assert solve('Z\n') == 'NO\n'
    assert solve('XO\n') == 'NO\n'
    assert solve('AAA\n') == 'YES\n'
    assert solve('AHHA\n') == 'YES\n'
    assert solve('BAB\n') == 'NO\n'
    assert solve('OMMMAAMMMO\n') == 'YES\n'
    assert solve('YYHUIUGYI\n') == 'NO\n'
    assert solve('TT\n') == 'YES\n'
    assert solve('UUU\n') == 'YES\n'
    assert solve('WYYW\n') == 'YES\n'
    assert solve('MITIM\n') == 'YES\n'
    assert solve('VO\n') == 'NO\n'
    assert solve('WWS\n') == 'NO\n'
    assert solve('VIYMAXXAVM\n') == 'NO\n'
    assert solve('OVWIHIWVYXMVAAAATOXWOIUUHYXHIHHVUIOOXWHOXTUUMUUVHVWWYUTIAUAITAOMHXWMTTOIVMIVOTHOVOIOHYHAOXWAUVWAVIVM\n') == 'NO\n'
    assert solve('CC\n') == 'NO\n'
    assert solve('QOQ\n') == 'NO\n'
    assert solve('AEEA\n') == 'NO\n'
    assert solve('OQQQO\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
