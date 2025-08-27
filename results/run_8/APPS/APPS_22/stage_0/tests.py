import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('oXoxoXo\n') == 'TAK\n'
    assert solve('bod\n') == 'TAK\n'
    assert solve('ER\n') == 'NIE\n'
    assert solve('o\n') == 'TAK\n'
    assert solve('a\n') == 'NIE\n'
    assert solve('opo\n') == 'NIE\n'
    assert solve('HCMoxkgbNb\n') == 'NIE\n'
    assert solve('vMhhXCMWDe\n') == 'NIE\n'
    assert solve('iIcamjTRFH\n') == 'NIE\n'
    assert solve('WvoWvvWovW\n') == 'TAK\n'
    assert solve('WXxAdbAxXW\n') == 'TAK\n'
    assert solve('vqMTUUTMpv\n') == 'TAK\n'
    assert solve('iii\n') == 'NIE\n'
    assert solve('AAWW\n') == 'NIE\n'
    assert solve('ss\n') == 'NIE\n'
    assert solve('i\n') == 'NIE\n'
    assert solve('ii\n') == 'NIE\n'
    assert solve('mm\n') == 'NIE\n'
    assert solve('LJ\n') == 'NIE\n'
    assert solve('m\n') == 'NIE\n'
    print('OK')

if __name__ == '__main__':
    main()
