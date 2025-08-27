import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1\n') == '5\n'
    assert solve('2 2\n') == '5\n'
    assert solve('3 2\n') == '9\n'
    assert solve('11 5\n') == '4367\n'
    assert solve('37 63\n') == '230574\n'
    assert solve('1 1\n') == '1\n'
    assert solve('350000 140000\n') == '453366\n'
    assert solve('350000 160000\n') == '155549\n'
    assert solve('350000 180000\n') == '708073\n'
    assert solve('350000 200000\n') == '504934\n'
    assert solve('400000 140000\n') == '956370\n'
    assert solve('400000 160000\n') == '480365\n'
    assert solve('400000 180000\n') == '376155\n'
    assert solve('400000 200000\n') == '388234\n'
    assert solve('450000 140000\n') == '175993\n'
    assert solve('450000 160000\n') == '926957\n'
    assert solve('450000 180000\n') == '135727\n'
    assert solve('450000 200000\n') == '997315\n'
    assert solve('500000 140000\n') == '775486\n'
    assert solve('500000 160000\n') == '298591\n'
    print('OK')

if __name__ == '__main__':
    main()
