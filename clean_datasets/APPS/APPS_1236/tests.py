import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n1 2 1\n') == 'Stannis\n'
    assert solve('3 1\n2 2 1\n') == 'Daenerys\n'
    assert solve('6 3\n5 20 12 7 14 101\n') == 'Stannis\n'
    assert solve('6 3\n346 118 330 1403 5244 480\n') == 'Daenerys\n'
    assert solve('7 4\n11 3532 99 3512 12 8 22\n') == 'Stannis\n'
    assert solve('9 4\n2 6 8 1 2 4 2 8 2\n') == 'Daenerys\n'
    assert solve('8 2\n1 3 22 45 21 132 78 901\n') == 'Daenerys\n'
    assert solve('1 1\n912959\n') == 'Stannis\n'
    assert solve('1 1\n107540\n') == 'Daenerys\n'
    assert solve('2 2\n67427 727097\n') == 'Daenerys\n'
    assert solve('2 2\n346010 923112\n') == 'Daenerys\n'
    assert solve('2 2\n125572 610583\n') == 'Stannis\n'
    assert solve('3 3\n198331 216610 697947\n') == 'Daenerys\n'
    assert solve('3 3\n349371 489962 45420\n') == 'Stannis\n'
    assert solve('4 4\n194368 948570 852413 562719\n') == 'Daenerys\n'
    assert solve('3 3\n814664 27142 437959\n') == 'Stannis\n'
    assert solve('3 3\n767153 643472 154791\n') == 'Daenerys\n'
    assert solve('4 4\n391529 690539 830662 546622\n') == 'Daenerys\n'
    assert solve('4 1\n1 1 2 2\n') == 'Stannis\n'
    assert solve('2 2\n1 2\n') == 'Stannis\n'
    print('OK')

if __name__ == '__main__':
    main()
