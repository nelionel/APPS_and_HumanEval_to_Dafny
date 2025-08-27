import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5\n') == 'unsafe\n'
    assert solve('100 2\n') == 'safe\n'
    assert solve('10 10\n') == 'unsafe\n'
    assert solve('21 20\n') == 'safe\n'
    assert solve('90 89\n') == 'safe\n'
    assert solve('99 99\n') == 'unsafe\n'
    assert solve('74 74\n') == 'unsafe\n'
    assert solve('63 64\n') == 'unsafe\n'
    assert solve('8 9\n') == 'unsafe\n'
    assert solve('100 100\n') == 'unsafe\n'
    assert solve('1 100\n') == 'unsafe\n'
    assert solve('100 1\n') == 'safe\n'
    assert solve('1 1\n') == 'unsafe\n'
    print('OK')

if __name__ == '__main__':
    main()
