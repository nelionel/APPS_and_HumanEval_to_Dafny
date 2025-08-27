import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1905\n') == 'YYMM\n'
    assert solve('0112\n') == 'AMBIGUOUS\n'
    assert solve('1700\n') == 'NA\n'
    assert solve('0101\n') == 'AMBIGUOUS\n'
    assert solve('1312\n') == 'YYMM\n'
    assert solve('0348\n') == 'MMYY\n'
    assert solve('9999\n') == 'NA\n'
    assert solve('0001\n') == 'YYMM\n'
    assert solve('0000\n') == 'NA\n'
    assert solve('0100\n') == 'MMYY\n'
    print('OK')

if __name__ == '__main__':
    main()
