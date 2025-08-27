import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1 2\n'
    assert solve('6\n') == '2 3\n'
    assert solve('4\n') == '1 4\n'
    assert solve('1\n') == '1 1\n'
    assert solve('24\n') == '8 3\n'
    assert solve('200560490130\n') == '448630 447051\n'
    assert solve('999999999989\n') == '1 999999999989\n'
    assert solve('1000000000000\n') == '4096 244140625\n'
    assert solve('999966000289\n') == '1 999966000289\n'
    assert solve('991921850317\n') == '1 991921850317\n'
    assert solve('997167959139\n') == '1043317 955767\n'
    assert solve('244641009859\n') == '15703 15579253\n'
    assert solve('483524125987\n') == '1967 245818061\n'
    assert solve('726702209411\n') == '623971 1164641\n'
    assert solve('965585325539\n') == '163 5923836353\n'
    assert solve('213058376259\n') == '3 71019458753\n'
    assert solve('690824608515\n') == '45 15351657967\n'
    assert solve('551519879446\n') == '142 3883942813\n'
    assert solve('179452405440\n') == '429120 418187\n'
    assert solve('665808572289\n') == '8043 82781123\n'
    print('OK')

if __name__ == '__main__':
    main()
