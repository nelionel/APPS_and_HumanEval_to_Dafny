import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '18\n'
    assert solve('3 -1\n') == '0\n'
    assert solve('30 -50\n') == '-1044\n'
    assert solve('2 -100\n') == '-100\n'
    assert solve('2 -1\n') == '-1\n'
    assert solve('2 0\n') == '1\n'
    assert solve('2 1\n') == '2\n'
    assert solve('2 100\n') == '101\n'
    assert solve('57 -11\n') == '969\n'
    assert solve('82 -82\n') == '-3402\n'
    assert solve('78 0\n') == '3003\n'
    assert solve('99 97\n') == '14357\n'
    assert solve('100 -100\n') == '-5049\n'
    assert solve('100 100\n') == '14850\n'
    assert solve('65 -64\n') == '-2080\n'
    print('OK')

if __name__ == '__main__':
    main()
