import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '9\n'
    assert solve('2\n') == '98\n'
    assert solve('123\n') == '460191684\n'
    assert solve('36018\n') == '966522825\n'
    assert solve('1000\n') == '184984484\n'
    assert solve('450002\n') == '488011307\n'
    assert solve('450010\n') == '627048630\n'
    assert solve('450015\n') == '589386062\n'
    assert solve('450020\n') == '747693025\n'
    assert solve('450030\n') == '600156687\n'
    assert solve('91304885\n') == '555850206\n'
    assert solve('7803372\n') == '140914139\n'
    assert solve('89317875\n') == '494668252\n'
    assert solve('1060874\n') == '720418082\n'
    assert solve('78876118\n') == '915018436\n'
    assert solve('18434582\n') == '752917978\n'
    assert solve('15764866\n') == '563424334\n'
    assert solve('79528725\n') == '778297907\n'
    assert solve('52556425\n') == '246384656\n'
    assert solve('86801054\n') == '164634517\n'
    print('OK')

if __name__ == '__main__':
    main()
