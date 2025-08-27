import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('IEAIAIO\n') == '28.0000000\n'
    assert solve('BYOB\n') == '5.8333333\n'
    assert solve('YISVOWEL\n') == '17.0500000\n'
    assert solve('EZYYOIYUZXEVRTOUYXIQ\n') == '124.0168163\n'
    assert solve('MTOESEPRFEIWAIWLAFJMGBIQB\n') == '127.2203685\n'
    assert solve('ZUBQNDCHHKWNWRVSDSRRRTGZDDPNTVJFKTCNGWND\n') == '7.5320861\n'
    assert solve('POKKJNWMNCSXBJLDWVG\n') == '6.0428477\n'
    assert solve('KZTNJQLPZVHZKZWIB\n') == '5.8202815\n'
    assert solve('A\n') == '1.0000000\n'
    assert solve('Z\n') == '0.0000000\n'
    print('OK')

if __name__ == '__main__':
    main()
