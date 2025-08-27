import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('-o-o--\n') == 'YES\n'
    assert solve('-o---\n') == 'YES\n'
    assert solve('-o---o-\n') == 'NO\n'
    assert solve('ooo\n') == 'YES\n'
    assert solve('---\n') == 'YES\n'
    assert solve('--o-o-----o----o--oo-o-----ooo-oo---o--\n') == 'YES\n'
    assert solve('-o--o-oo---o-o-o--o-o----oo------oo-----o----o-o-o--oo-o--o---o--o----------o---o-o-oo---o--o-oo-o--\n') == 'NO\n'
    assert solve('-ooo--\n') == 'YES\n'
    assert solve('---o--\n') == 'YES\n'
    assert solve('oo-ooo\n') == 'NO\n'
    assert solve('------o-o--o-----o--\n') == 'YES\n'
    assert solve('--o---o----------o----o----------o--o-o-----o-oo---oo--oo---o-------------oo-----o-------------o---o\n') == 'YES\n'
    assert solve('----------------------------------------------------------------------------------------------------\n') == 'YES\n'
    assert solve('-oo-oo------\n') == 'YES\n'
    assert solve('---------------------------------o----------------------------oo------------------------------------\n') == 'NO\n'
    assert solve('oo--o--o--------oo----------------o-----------o----o-----o----------o---o---o-----o---------ooo---\n') == 'NO\n'
    assert solve('--o---oooo--o-o--o-----o----ooooo--o-oo--o------oooo--------------ooo-o-o----\n') == 'NO\n'
    assert solve('-----------------------------o--o-o-------\n') == 'YES\n'
    assert solve('o-oo-o--oo----o-o----------o---o--o----o----o---oo-ooo-o--o-\n') == 'YES\n'
    assert solve('oooooooooo-ooo-oooooo-ooooooooooooooo--o-o-oooooooooooooo-oooooooooooooo\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
