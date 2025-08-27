import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1098\n') == '20\n'
    assert solve('10\n') == '19\n'
    assert solve('1000000000\n') == '91\n'
    assert solve('1\n') == '9\n'
    assert solve('9\n') == '9\n'
    assert solve('10119\n') == '35\n'
    assert solve('1337\n') == '24\n'
    assert solve('51\n') == '18\n'
    assert solve('99\n') == '10\n'
    assert solve('79\n') == '10\n'
    assert solve('29\n') == '10\n'
    assert solve('633\n') == '22\n'
    assert solve('9000\n') == '37\n'
    assert solve('99999999\n') == '10\n'
    assert solve('932415950\n') == '53\n'
    assert solve('90\n') == '19\n'
    assert solve('45\n') == '14\n'
    assert solve('22\n') == '17\n'
    assert solve('987654321\n') == '46\n'
    assert solve('599\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
