import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n') == '4\n'
    assert solve('4 4\n') == '1\n'
    assert solve('1 1\n') == '0\n'
    assert solve('20000000 10000000\n') == '176305083\n'
    assert solve('10000000000000 10000000000000\n') == '869957328\n'
    assert solve('1 10000000000000\n') == '999930006\n'
    assert solve('10000000000000 1\n') == '0\n'
    assert solve('100 100\n') == '1701\n'
    assert solve('1000 1000\n') == '176919\n'
    assert solve('500 1000\n') == '294117\n'
    assert solve('1010 435\n') == '48431\n'
    assert solve('997167959139 7344481199252\n') == '695194729\n'
    assert solve('7244641009859 6300054748096\n') == '955368330\n'
    assert solve('3483524125987 5259923264237\n') == '953462184\n'
    assert solve('9726702209411 4215496813081\n') == '517714807\n'
    assert solve('5965585325539 3175365329221\n') == '286054680\n'
    assert solve('2213058376259 2126643910770\n') == '971336268\n'
    assert solve('8451941492387 3119072235422\n') == '394884104\n'
    assert solve('4690824608515 2078940751563\n') == '858876367\n'
    assert solve('1666199186071 28985049\n') == '729884985\n'
    print('OK')

if __name__ == '__main__':
    main()
