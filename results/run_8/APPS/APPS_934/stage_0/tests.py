import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AS\n2H 4C TH JH AD\n') == 'YES\n'
    assert solve('2H\n3D 4C AC KD AS\n') == 'NO\n'
    assert solve('4D\nAS AC AD AH 5H\n') == 'YES\n'
    assert solve('3D\n8S 4S 2C AS 6H\n') == 'NO\n'
    assert solve('7H\nTC 4C KC AD 9S\n') == 'NO\n'
    assert solve('KH\n3C QD 9S KS 8D\n') == 'YES\n'
    assert solve('4H\nJH QC 5H 9H KD\n') == 'YES\n'
    assert solve('9H\nKC 6D KD 4C 2S\n') == 'NO\n'
    assert solve('AD\nQC 5S 4H JH 2S\n') == 'NO\n'
    assert solve('QC\nQD KS AH 7S 2S\n') == 'YES\n'
    assert solve('7H\n4H 6D AC KH 8H\n') == 'YES\n'
    assert solve('4S\n9D 4D 5S 7D 5D\n') == 'YES\n'
    assert solve('AS\n2H 4C TH JH TS\n') == 'YES\n'
    assert solve('AS\n2S 3S 4S 5S 6S\n') == 'YES\n'
    assert solve('KS\nAD 2D 3D 4D 5D\n') == 'NO\n'
    assert solve('7S\n7H 2H 3H 4H 5H\n') == 'YES\n'
    assert solve('AS\n4H 4C TH JH TS\n') == 'YES\n'
    assert solve('7S\n2H 4H 5H 6H 2S\n') == 'YES\n'
    assert solve('AS\n2H 4C TH JH KS\n') == 'YES\n'
    assert solve('AS\n2S 2H 3H 4H 5H\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
