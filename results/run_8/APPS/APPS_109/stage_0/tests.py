import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 2 3\n') == '2.0000000000\n'
    assert solve('12 17 9 40\n') == '32.8333333333\n'
    assert solve('1 1 1 1\n') == '1.0000000000\n'
    assert solve('10 10 5 100\n') == '25.0000000000\n'
    assert solve('7 1 1 4\n') == '0.5714285714\n'
    assert solve('1000 1000 59 100000\n') == '392.2854657164\n'
    assert solve('100000 100000 1000 100000\n') == '10.2028343872\n'
    assert solve('100000 100000 100000 100000\n') == '100000.0000000000\n'
    assert solve('3 100000 2 88700\n') == '1.7740177402\n'
    assert solve('200 100000 55 100000\n') == '20.7303724833\n'
    assert solve('74 2 1 36\n') == '0.2432432432\n'
    assert solve('2 59 1 112\n') == '0.9491525424\n'
    assert solve('96 33 24 928\n') == '299.8356164384\n'
    assert solve('20 78 8 997\n') == '55.2026002167\n'
    assert solve('44 22 13 515\n') == '139.7312500000\n'
    assert solve('68 66 33 2353\n') == '930.8962418301\n'
    assert solve('96 7 4 534\n') == '14.6129032258\n'
    assert solve('20 59 2 88\n') == '0.3194192377\n'
    assert solve('45 3 1 35\n') == '0.2592592593\n'
    assert solve('69 48 18 167\n') == '33.5657568238\n'
    print('OK')

if __name__ == '__main__':
    main()
