import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 1 1\n') == '9\n'
    assert solve('77 7 7\n') == '7\n'
    assert solve('114 5 14\n') == '6\n'
    assert solve('1 1 2\n') == '0\n'
    assert solve('462 183 8\n') == '19\n'
    assert solve('462 183 8\n') == '19\n'
    assert solve('462 183 8\n') == '19\n'
    assert solve('462 183 8\n') == '19\n'
    assert solve('462 183 8\n') == '19\n'
    assert solve('462 183 8\n') == '19\n'
    assert solve('462 183 8\n') == '19\n'
    assert solve('10000000000000000 1 1\n') == '674074074074073\n'
    assert solve('2155990066796462 2710473050636183 563261158\n') == '239230\n'
    assert solve('552719169048748 7822730034794389 374302919\n') == '92291\n'
    assert solve('6895788044242644 3474119895793364 732614708\n') == '588285\n'
    assert solve('9230573804495452 8577408935470783 90893866\n') == '6347082\n'
    assert solve('5363062262667637 2932858345469643 449197576\n') == '746200\n'
    assert solve('1951414609070432 8979282171178729 260239468\n') == '468658\n'
    assert solve('6289344232651169 4170875805886064 618522710\n') == '635520\n'
    assert solve('111984789523940 8017182602114316 976839488\n') == '7164\n'
    print('OK')

if __name__ == '__main__':
    main()
