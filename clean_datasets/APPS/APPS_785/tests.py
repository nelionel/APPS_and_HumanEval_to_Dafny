import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 5\n') == '18\n3 6\n'
    assert solve('2 4 4\n') == '16\n4 4\n'
    assert solve('1 1 1\n') == '6\n1 6\n'
    assert solve('1 1000000000 1000000000\n') == '1000000000000000000\n1000000000 1000000000\n'
    assert solve('8 7 5\n') == '48\n8 6\n'
    assert solve('1000000000 1 1\n') == '6000000000\n1 6000000000\n'
    assert solve('1000000000 1000000000 1000000000\n') == '1000000000000000000\n1000000000 1000000000\n'
    assert solve('800000003 7 7\n') == '4800000018\n11 436363638\n'
    assert solve('11 7 7\n') == '70\n7 10\n'
    assert solve('1000000000 1 1\n') == '6000000000\n1 6000000000\n'
    assert solve('100000 100 1000\n') == '600000\n100 6000\n'
    assert solve('1000000000 6000 1000000\n') == '6000000000\n6000 1000000\n'
    assert solve('1 1000000000 1000000000\n') == '1000000000000000000\n1000000000 1000000000\n'
    assert solve('980000000 2 100000\n') == '5880000000\n2 2940000000\n'
    assert solve('13 7 6\n') == '78\n13 6\n'
    assert solve('16 19 5\n') == '100\n20 5\n'
    assert solve('258180623 16000 16000\n') == '1549083738\n16067 96414\n'
    assert solve('999999937 1 7\n') == '5999999622\n1 5999999622\n'
    assert solve('999999937 7 1\n') == '5999999622\n5999999622 1\n'
    assert solve('999999991 1000000 12\n') == '5999999946\n89552238 67\n'
    print('OK')

if __name__ == '__main__':
    main()
