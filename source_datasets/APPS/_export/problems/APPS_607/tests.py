import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 993244853\n') == '1\n'
    assert solve('2 993244853\n') == '6\n'
    assert solve('3 993244853\n') == '32\n'
    assert solve('2019 993244853\n') == '923958830\n'
    assert solve('2020 437122297\n') == '265955509\n'
    assert solve('250000 993244853\n') == '872048421\n'
    assert solve('244435 994838543\n') == '634651929\n'
    assert solve('234324 994631069\n') == '720229385\n'
    assert solve('249996 997202249\n') == '633673455\n'
    assert solve('32433 992864681\n') == '302084847\n'
    assert solve('4 389349601\n') == '180\n'
    assert solve('5 141602633\n') == '1116\n'
    assert solve('6 223676287\n') == '7728\n'
    assert solve('7 110998807\n') == '59904\n'
    assert solve('8 848339069\n') == '518400\n'
    assert solve('9 298827211\n') == '4982400\n'
    assert solve('10 876938317\n') == '52842240\n'
    assert solve('11 739198003\n') == '614200320\n'
    assert solve('12 273157301\n') == '122791732\n'
    assert solve('13 797912417\n') == '234147739\n'
    print('OK')

if __name__ == '__main__':
    main()
