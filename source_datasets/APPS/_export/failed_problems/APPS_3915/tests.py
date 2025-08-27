import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '40\n'
    assert solve('1 42\n') == '1\n'
    assert solve('6 4\n') == '172\n'
    assert solve('3 1\n') == '2530\n'
    assert solve('42 1\n') == '1179858\n'
    assert solve('10000 239\n') == '1168638\n'
    assert solve('5 8\n') == '16\n'
    assert solve('7 11\n') == '16\n'
    assert solve('16 60\n') == '1\n'
    assert solve('214 210\n') == '40\n'
    assert solve('620 35\n') == '251262\n'
    assert solve('940 480\n') == '1372\n'
    assert solve('1307 3420\n') == '1\n'
    assert solve('6811 5416\n') == '66\n'
    assert solve('7 267\n') == '1\n'
    assert solve('106 6\n') == '250300\n'
    assert solve('10000 10000\n') == '40\n'
    assert solve('10000 9999\n') == '40\n'
    assert solve('9999 9998\n') == '40\n'
    assert solve('9999 9999\n') == '40\n'
    print('OK')

if __name__ == '__main__':
    main()
