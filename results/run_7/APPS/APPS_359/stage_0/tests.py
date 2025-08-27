import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 18 13\n') == '0.50000000000000000000\n'
    assert solve('4 4 4\n') == '0.00000000000000000000\n'
    assert solve('3 4 3\n') == '-1\n'
    assert solve('9 81 23\n') == '-1\n'
    assert solve('11 21 21\n') == '5.00000000000000000000\n'
    assert solve('55 178 996\n') == '-1\n'
    assert solve('8 81 60\n') == '-1\n'
    assert solve('3 1000000000 1000000000\n') == '0.00000000299999980413\n'
    assert solve('1000000000 1000000000 1000000000\n') == '0.00000000000000000000\n'
    assert solve('1 1000000000 1000000000\n') == '0.00000000000000000000\n'
    assert solve('6 1000000000 1000000000\n') == '0.00000002400000020941\n'
    assert solve('6 1000000000 956431324\n') == '-1\n'
    assert solve('546 182989 371991\n') == '235.00000000000000000000\n'
    assert solve('45 654489 357075\n') == '1.50000000000000000000\n'
    assert solve('97259 999895180 999895180\n') == '7.06740589436958543956\n'
    assert solve('453145 999531525 999531525\n') == '157.20761559385573491454\n'
    assert solve('2233224 998602326 998602326\n') == '783.92410714272409677505\n'
    assert solve('8710006 993275594 993275594\n') == '2912.26086956448853015900\n'
    assert solve('599950915 648757793 648757793\n') == '24403439.00000000000000000000\n'
    assert solve('85556375 910931345 910931345\n') == '5033417.72727273404598236084\n'
    print('OK')

if __name__ == '__main__':
    main()
