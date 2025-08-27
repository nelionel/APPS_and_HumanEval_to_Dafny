import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '6\n'
    assert solve('4\n') == '18\n'
    assert solve('5\n') == '38\n'
    assert solve('6\n') == '68\n'
    assert solve('7\n') == '110\n'
    assert solve('8\n') == '166\n'
    assert solve('9\n') == '238\n'
    assert solve('10\n') == '328\n'
    assert solve('100\n') == '333298\n'
    assert solve('101\n') == '343398\n'
    assert solve('102\n') == '353700\n'
    assert solve('103\n') == '364206\n'
    assert solve('104\n') == '374918\n'
    assert solve('105\n') == '385838\n'
    assert solve('106\n') == '396968\n'
    assert solve('107\n') == '408310\n'
    assert solve('108\n') == '419866\n'
    assert solve('109\n') == '431638\n'
    assert solve('110\n') == '443628\n'
    assert solve('500\n') == '41666498\n'
    print('OK')

if __name__ == '__main__':
    main()
