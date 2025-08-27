import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 2 2\n') == '14\n'
    assert solve('314 159 2653 589\n') == '602215194\n'
    assert solve('1 1 1000000 1000000\n') == '625314154\n'
    assert solve('349 602 998593 983904\n') == '601079779\n'
    assert solve('33400 31000 33400 593020\n') == '67962523\n'
    assert solve('1999 1322 290329 1325\n') == '333678807\n'
    assert solve('799999 789898 979797 999999\n') == '50188529\n'
    assert solve('1000000 1000000 1000000 1000000\n') == '192151600\n'
    assert solve('53245 34234 643323 948342\n') == '574642047\n'
    assert solve('3 3 3 3\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
