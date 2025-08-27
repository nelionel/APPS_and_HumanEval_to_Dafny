import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '6.4641016\n'
    assert solve('6 1\n') == '1.0000000\n'
    assert solve('100 100\n') == '3.2429391\n'
    assert solve('5 6\n') == '8.5555200\n'
    assert solve('7 5\n') == '3.8321081\n'
    assert solve('8 3\n') == '1.8597432\n'
    assert solve('10 5\n') == '2.2360680\n'
    assert solve('4 2\n') == '4.8284271\n'
    assert solve('5 6\n') == '8.5555200\n'
    assert solve('7 3\n') == '2.2992648\n'
    assert solve('9 5\n') == '2.5990168\n'
    assert solve('10 3\n') == '1.3416408\n'
    assert solve('4 9\n') == '21.7279221\n'
    assert solve('4 35\n') == '84.4974747\n'
    assert solve('7 3\n') == '2.2992648\n'
    assert solve('9 76\n') == '39.5050557\n'
    assert solve('3 32\n') == '206.8512517\n'
    assert solve('5 100\n') == '142.5919998\n'
    assert solve('8 57\n') == '35.3351211\n'
    assert solve('10 25\n') == '11.1803399\n'
    print('OK')

if __name__ == '__main__':
    main()
