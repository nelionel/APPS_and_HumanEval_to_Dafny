import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n') == '0\n'
    assert solve('10\n') == '1\n'
    assert solve('100\n') == '543\n'
    assert solve('1\n') == '0\n'
    assert solve('13\n') == '1\n'
    assert solve('14\n') == '2\n'
    assert solve('19\n') == '3\n'
    assert solve('20\n') == '8\n'
    assert solve('27\n') == '14\n'
    assert solve('28\n') == '32\n'
    assert solve('51\n') == '86\n'
    assert solve('52\n') == '123\n'
    assert solve('54\n') == '131\n'
    assert solve('77\n') == '323\n'
    assert solve('78\n') == '324\n'
    assert solve('90\n') == '384\n'
    assert solve('91\n') == '391\n'
    assert solve('92\n') == '491\n'
    assert solve('94\n') == '529\n'
    assert solve('99\n') == '529\n'
    print('OK')

if __name__ == '__main__':
    main()
