import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\n') == '2'
    assert solve('2 3\n') == '5'
    assert solve('3 6\n') == '10'
    assert solve('10 1024\n') == '2046'
    assert solve('10 577\n') == '1345'
    assert solve('11 550\n') == '408'
    assert solve('19 12783\n') == '503251'
    assert solve('28 72803174\n') == '50649698'
    assert solve('39 457181784666\n') == '830699159852'
    assert solve('12 955\n') == '2871'
    assert solve('13 154\n') == '7770'
    assert solve('14 2334\n') == '9440'
    assert solve('15 15512\n') == '14926'
    assert solve('16 21395\n') == '2899'
    assert solve('17 80239\n') == '177237'
    assert solve('18 153276\n') == '328766'
    assert solve('20 589266\n') == '1505684'
    assert solve('21 1687606\n') == '3522472'
    assert solve('24 14428281\n') == '26969983'
    assert solve('29 113463931\n') == '347736449'
    print('OK')

if __name__ == '__main__':
    main()
