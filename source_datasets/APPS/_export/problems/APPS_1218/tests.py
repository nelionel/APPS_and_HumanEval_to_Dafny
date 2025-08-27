import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n') == '2\n'
    assert solve('5 5\n') == '1\n'
    assert solve('8 4\n') == '-1\n'
    assert solve('1000000000000000000 1000000000\n') == '-1\n'
    assert solve('499999998500000001 1000000000\n') == '999955279\n'
    assert solve('499999998500000000 1000000000\n') == '999955279\n'
    assert solve('499999999500000000 1000000000\n') == '999999998\n'
    assert solve('499999999500000001 1000000000\n') == '999999999\n'
    assert solve('525 34\n') == '25\n'
    assert solve('223265034477 726990\n') == '440662\n'
    assert solve('15597035789572051 185473109\n') == '128849771\n'
    assert solve('499999999500000002 1000000000\n') == '-1\n'
    assert solve('1 1000000000\n') == '0\n'
    assert solve('1000000000 2\n') == '-1\n'
    assert solve('462498979 204468265\n') == '3\n'
    assert solve('2107921 542531\n') == '4\n'
    assert solve('131 49\n') == '3\n'
    assert solve('20171878992939541 200857557\n') == '200853401\n'
    assert solve('399812655947 894219\n') == '893030\n'
    assert solve('93 17\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
