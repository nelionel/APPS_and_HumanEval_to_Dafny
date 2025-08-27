import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '6\n'
    assert solve('10\n') == '10\n'
    assert solve('999999999\n') == '1999999998\n'
    assert solve('1\n') == '2\n'
    assert solve('2\n') == '2\n'
    assert solve('36426\n') == '36426\n'
    assert solve('79445\n') == '158890\n'
    assert solve('90081\n') == '180162\n'
    assert solve('433933447\n') == '867866894\n'
    assert solve('476190629\n') == '952381258\n'
    assert solve('262703497\n') == '525406994\n'
    assert solve('1000000000\n') == '1000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
