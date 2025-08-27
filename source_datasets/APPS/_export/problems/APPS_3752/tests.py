import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 6\n') == '6.5\n'
    assert solve('4 2 20\n') == '20.0\n'
    assert solve('8 10 9\n') == '10.0\n'
    assert solve('43 50 140\n') == '150.5\n'
    assert solve('251 79 76\n') == '76.0\n'
    assert solve('892 67 1000\n') == '1023.0\n'
    assert solve('1000 1000 1000\n') == '1000.0\n'
    assert solve('87 4 1000\n') == '1005.5\n'
    assert solve('1 629 384378949109878497\n') == '767537647587662141\n'
    assert solve('2124 6621 12695\n') == '19018\n'
    assert solve('27548 68747 111\n') == '111.0\n'
    assert solve('74974 46016 1000000000\n') == '1102134775.0\n'
    assert solve('223 844 704\n') == '1014.5\n'
    assert solve('1 558 743\n') == '1483\n'
    assert solve('43 387 402\n') == '718\n'
    assert solve('972 2 763\n') == '763.0\n'
    assert solve('330 167 15\n') == '15.0\n'
    assert solve('387 43 650\n') == '650.0\n'
    assert solve('1 314 824\n') == '1642\n'
    assert solve('2 4 18\n') == '24.0\n'
    print('OK')

if __name__ == '__main__':
    main()
