import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 1\n') == '3.500000000000\n'
    assert solve('6 3\n') == '4.958333333333\n'
    assert solve('2 2\n') == '1.750000000000\n'
    assert solve('5 4\n') == '4.433600000000\n'
    assert solve('5 8\n') == '4.814773760000\n'
    assert solve('3 10\n') == '2.982641534996\n'
    assert solve('3 6\n') == '2.910836762689\n'
    assert solve('1 8\n') == '1.000000000000\n'
    assert solve('24438 9\n') == '21994.699969310015\n'
    assert solve('94444 9\n') == '85000.099992058866\n'
    assert solve('8 66716\n') == '8.000000000000\n'
    assert solve('4 25132\n') == '4.000000000000\n'
    assert solve('51520 73331\n') == '51519.682650242677\n'
    assert solve('54230 31747\n') == '54228.743352775018\n'
    assert solve('24236 90163\n') == '24235.975171545670\n'
    assert solve('26946 99523\n') == '26945.974480086279\n'
    assert solve('50323 7\n') == '44033.124988408454\n'
    assert solve('53033 3\n') == '39775.249995286234\n'
    assert solve('55743 5\n') == '46452.999992525307\n'
    assert solve('59964 79\n') == '59214.949890211828\n'
    print('OK')

if __name__ == '__main__':
    main()
