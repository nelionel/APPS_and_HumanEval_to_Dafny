import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1'
    assert solve('3\n') == '4'
    assert solve('6\n') == '120'
    assert solve('10\n') == '15120'
    assert solve('64\n') == '676169815'
    assert solve('1227\n') == '9412302'
    assert solve('49152\n') == '468540828'
    assert solve('1000000\n') == '943169120'
    assert solve('524288\n') == '948408574'
    assert solve('786431\n') == '973886300'
    assert solve('999999\n') == '88378773'
    assert solve('217292\n') == '936105571'
    assert solve('16339\n') == '166382218'
    assert solve('4\n') == '2'
    assert solve('5\n') == '6'
    assert solve('7\n') == '600'
    assert solve('8\n') == '240'
    assert solve('9\n') == '1440'
    assert solve('50\n') == '938830187'
    assert solve('87\n') == '247668980'
    print('OK')

if __name__ == '__main__':
    main()
