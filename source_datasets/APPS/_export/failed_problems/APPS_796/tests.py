import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '7\n'
    assert solve('123 456789\n') == '689974806\n'
    assert solve('250 1000000000\n') == '770503193\n'
    assert solve('250 1\n') == '1\n'
    assert solve('1 3\n') == '1\n'
    assert solve('3 497285769\n') == '790515254\n'
    assert solve('3 212096267\n') == '501206544\n'
    assert solve('4 221874066\n') == '274467242\n'
    assert solve('244 315404017\n') == '868949606\n'
    assert solve('218 325181815\n') == '230476135\n'
    assert solve('246 629926913\n') == '283598434\n'
    assert solve('216 639704712\n') == '319243107\n'
    assert solve('244 22597665\n') == '56808536\n'
    assert solve('218 737408162\n') == '720936813\n'
    assert solve('242 747185961\n') == '365665959\n'
    assert solve('220 51931060\n') == '944377763\n'
    assert solve('244 61708858\n') == '84446310\n'
    assert solve('216 104981514\n') == '943178465\n'
    assert solve('208 1\n') == '1\n'
    assert solve('236 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
