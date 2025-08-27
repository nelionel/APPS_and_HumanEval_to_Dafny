import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n') == '4\n'
    assert solve('8 5\n') == '3\n'
    assert solve('22 4\n') == '6\n'
    assert solve('4 3\n') == '3\n'
    assert solve('57 27\n') == '4\n'
    assert solve('61 3\n') == '9\n'
    assert solve('5 4\n') == '3\n'
    assert solve('10 6\n') == '3\n'
    assert solve('20 10\n') == '4\n'
    assert solve('30 5\n') == '6\n'
    assert solve('25 24\n') == '3\n'
    assert solve('25 3\n') == '7\n'
    assert solve('12 7\n') == '3\n'
    assert solve('18 6\n') == '5\n'
    assert solve('100000 3\n') == '25\n'
    assert solve('100000 9999\n') == '7\n'
    assert solve('9999 3\n') == '20\n'
    assert solve('5323 32\n') == '13\n'
    assert solve('6666 66\n') == '12\n'
    assert solve('38578 32201\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
