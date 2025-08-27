import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '2\n'
    assert solve('39 14\n') == '74764168\n'
    assert solve('44 350\n') == '15060087\n'
    assert solve('22 444\n') == '0\n'
    assert solve('1 0\n') == '1\n'
    assert solve('34 712\n') == '0\n'
    assert solve('10 82\n') == '0\n'
    assert solve('17 222\n') == '0\n'
    assert solve('40 1062\n') == '0\n'
    assert solve('38 716\n') == '810790165\n'
    assert solve('11 102\n') == '0\n'
    assert solve('20 350\n') == '0\n'
    assert solve('32 1000\n') == '0\n'
    assert solve('15 154\n') == '0\n'
    assert solve('1 0\n') == '1\n'
    assert solve('12 55\n') == '0\n'
    assert solve('35 289\n') == '0\n'
    assert solve('12 0\n') == '1\n'
    assert solve('34 123\n') == '0\n'
    assert solve('7 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
