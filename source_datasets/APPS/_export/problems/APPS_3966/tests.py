import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 1 5\n') == '26\n'
    assert solve('1\n10\n') == '10\n'
    assert solve('10\n8 10 2 5 6 2 4 7 2 1\n') == '376\n'
    assert solve('10\n171308 397870 724672 431255 228496 892002 542924 718337 888642 161821\n') == '40204082\n'
    assert solve('10\n1 2 2 2 4 5 6 7 8 10\n') == '376\n'
    assert solve('10\n161821 171308 228496 397870 431255 542924 718337 724672 888642 892002\n') == '40204082\n'
    assert solve('1\n397870\n') == '397870\n'
    assert solve('1\n1000000\n') == '1000000\n'
    assert solve('10\n10 8 7 6 5 4 2 2 2 1\n') == '376\n'
    assert solve('10\n892002 888642 724672 718337 542924 431255 397870 228496 171308 161821\n') == '40204082\n'
    assert solve('10\n5 2 6 10 10 10 10 2 2 5\n') == '485\n'
    assert solve('10\n431255 724672 228496 397870 397870 397870 397870 724672 888642 431255\n') == '36742665\n'
    assert solve('10\n2 2 2 5 5 6 10 10 10 10\n') == '485\n'
    assert solve('10\n228496 397870 397870 397870 397870 431255 431255 724672 724672 888642\n') == '36742665\n'
    assert solve('10\n10 10 10 10 6 5 5 2 2 2\n') == '485\n'
    assert solve('10\n888642 724672 724672 431255 431255 397870 397870 397870 397870 228496\n') == '36742665\n'
    assert solve('10\n10 10 10 10 10 10 10 10 10 10\n') == '640\n'
    assert solve('10\n1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000\n') == '64000000\n'
    assert solve('1\n397870\n') == '397870\n'
    assert solve('2\n1 2\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
