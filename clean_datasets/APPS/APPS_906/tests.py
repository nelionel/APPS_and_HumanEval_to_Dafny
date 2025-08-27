import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 -1\n') == '1\n'
    assert solve('1 3 1\n') == '1\n'
    assert solve('3 3 -1\n') == '16\n'
    assert solve('2 7 1\n') == '64\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('2 4 -1\n') == '8\n'
    assert solve('173 69 -1\n') == '814271739\n'
    assert solve('110 142 1\n') == '537040244\n'
    assert solve('162 162 -1\n') == '394042552\n'
    assert solve('49 153 -1\n') == '412796600\n'
    assert solve('94 182 1\n') == '33590706\n'
    assert solve('106666666 233333333 1\n') == '121241754\n'
    assert solve('2 2 1\n') == '2\n'
    assert solve('146 34 -1\n') == '742752757\n'
    assert solve('94 86 -1\n') == '476913727\n'
    assert solve('2529756051797760 2682355969139391 -1\n') == '0\n'
    assert solve('3126690179932000 2474382898739836 -1\n') == '917305624\n'
    assert solve('3551499873841921 2512677762780671 -1\n') == '350058339\n'
    assert solve('3613456196418270 2872267429531501 1\n') == '223552863\n'
    assert solve('2886684369091916 3509787933422130 1\n') == '341476979\n'
    print('OK')

if __name__ == '__main__':
    main()
