import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1 1 1 1\n') == '6\n'
    assert solve('1 2 1 2 1 2\n') == '13\n'
    assert solve('2 4 5 3 3 6\n') == '83\n'
    assert solve('45 19 48 18 46 21\n') == '6099\n'
    assert solve('66 6 65 6 66 5\n') == '5832\n'
    assert solve('7 5 4 8 4 5\n') == '175\n'
    assert solve('3 2 1 4 1 2\n') == '25\n'
    assert solve('7 1 7 3 5 3\n') == '102\n'
    assert solve('9 2 9 3 8 3\n') == '174\n'
    assert solve('1 6 1 5 2 5\n') == '58\n'
    assert solve('41 64 48 61 44 68\n') == '17488\n'
    assert solve('1 59 2 59 1 60\n') == '3838\n'
    assert solve('30 36 36 32 34 38\n') == '7052\n'
    assert solve('50 40 46 38 52 34\n') == '11176\n'
    assert solve('4 60 4 60 4 60\n') == '4576\n'
    assert solve('718 466 729 470 714 481\n') == '2102808\n'
    assert solve('131 425 143 461 95 473\n') == '441966\n'
    assert solve('125 7 128 8 124 11\n') == '20215\n'
    assert solve('677 303 685 288 692 296\n') == '1365807\n'
    assert solve('1 577 7 576 2 582\n') == '342171\n'
    print('OK')

if __name__ == '__main__':
    main()
