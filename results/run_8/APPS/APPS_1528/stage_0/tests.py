import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 7\n') == '4\n'
    assert solve('1 1\n') == '0\n'
    assert solve('50 4321098765432109\n') == '2160549382716056\n'
    assert solve('1 5\n') == '3\n'
    assert solve('50 50\n') == '0\n'
    assert solve('50 51\n') == '1\n'
    assert solve('50 2251799813685246\n') == '1125899906842623\n'
    assert solve('50 2251799813685247\n') == '1125899906842624\n'
    assert solve('50 2251799813685297\n') == '1125899906842625\n'
    assert solve('50 4503599627370442\n') == '2251799813685246\n'
    assert solve('50 4503599627370493\n') == '2251799813685247\n'
    assert solve('40 267599839143\n') == '133799919575\n'
    assert solve('49 1837933630796584\n') == '918966815398293\n'
    assert solve('50 4153684426832702\n') == '2076842213416348\n'
    assert solve('50 1392570944363648\n') == '696285472181823\n'
    assert solve('50 604208208396631\n') == '302104104198311\n'
    print('OK')

if __name__ == '__main__':
    main()
