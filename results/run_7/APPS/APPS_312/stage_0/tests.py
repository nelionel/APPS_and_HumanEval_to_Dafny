import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '2'
    assert solve('4 3\n') == '2'
    assert solve('5 5\n') == '4'
    assert solve('10 5\n') == '6'
    assert solve('20 13\n') == '12'
    assert solve('51 1\n') == '2'
    assert solve('100 50\n') == '51'
    assert solve('100 51\n') == '50'
    assert solve('100 49\n') == '50'
    assert solve('1000000000 1000000000\n') == '999999999'
    assert solve('1000000000 1\n') == '2'
    assert solve('1000000000 100000000\n') == '100000001'
    assert solve('1000000000 500000000\n') == '500000001'
    assert solve('1000000000 123124\n') == '123125'
    assert solve('12412523 125123\n') == '125124'
    assert solve('54645723 432423\n') == '432424'
    assert solve('1 1\n') == '1'
    assert solve('262833325 131416663\n') == '131416662'
    assert solve('477667530 238833766\n') == '238833765'
    assert solve('692501734 346250868\n') == '346250867'
    print('OK')

if __name__ == '__main__':
    main()
