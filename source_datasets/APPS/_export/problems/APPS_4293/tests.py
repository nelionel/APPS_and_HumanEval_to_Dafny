import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3 4\n') == '4\n'
    assert solve('3 2 3\n') == '5\n'
    assert solve('14 34 69\n') == '48\n'
    assert solve('43 96 51\n') == '94\n'
    assert solve('57 22 65\n') == '79\n'
    assert solve('27 85 26\n') == '53\n'
    assert solve('99 62 92\n') == '154\n'
    assert solve('90 52 43\n') == '95\n'
    assert solve('63 63 12\n') == '75\n'
    assert solve('97 25 97\n') == '122\n'
    assert solve('26 35 35\n') == '61\n'
    assert solve('100 100 100\n') == '200\n'
    print('OK')

if __name__ == '__main__':
    main()
