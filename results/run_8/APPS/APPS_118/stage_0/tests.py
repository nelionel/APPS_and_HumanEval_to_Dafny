import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 10 4\n') == 'NO\n'
    assert solve('3 10 3\n') == 'YES\n'
    assert solve('3 8 51\n') == 'YES\n'
    assert solve('3 8 52\n') == 'YES\n'
    assert solve('456947336 740144 45\n') == 'NO\n'
    assert solve('33 232603 599417964\n') == 'YES\n'
    assert solve('4363010 696782227 701145238\n') == 'YES\n'
    assert solve('9295078 2 6\n') == 'NO\n'
    assert solve('76079 281367 119938421\n') == 'YES\n'
    assert solve('93647 7 451664565\n') == 'YES\n'
    assert solve('5 18553 10908\n') == 'NO\n'
    assert solve('6 52 30\n') == 'NO\n'
    assert solve('6431 855039 352662\n') == 'NO\n'
    assert solve('749399100 103031711 761562532\n') == 'NO\n'
    assert solve('21 65767 55245\n') == 'NO\n'
    assert solve('4796601 66897 4860613\n') == 'NO\n'
    assert solve('8 6728951 860676\n') == 'NO\n'
    assert solve('914016 6 914019\n') == 'NO\n'
    assert solve('60686899 78474 60704617\n') == 'NO\n'
    assert solve('3 743604 201724\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
