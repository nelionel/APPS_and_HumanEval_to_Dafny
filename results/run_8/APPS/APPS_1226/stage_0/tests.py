import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1 3\n') == '7\n'
    assert solve('1000000000 141421 173205\n') == '34076506\n'
    assert solve('2 1 2\n') == '0\n'
    assert solve('816288818 4784 168417\n') == '506641857\n'
    assert solve('699889611 31932 135902\n') == '784137353\n'
    assert solve('700770875 78537 123857\n') == '157570923\n'
    assert solve('752655475 86918 129211\n') == '898460535\n'
    assert solve('261214299 38506 63340\n') == '136046167\n'
    assert solve('424043074 60016 161868\n') == '302424266\n'
    assert solve('649882392 24593 96263\n') == '562001993\n'
    assert solve('136174408 36991 90310\n') == '494859062\n'
    assert solve('868323304 11431 177068\n') == '805100513\n'
    assert solve('645409489 49218 91757\n') == '108265553\n'
    assert solve('3 1 2\n') == '1\n'
    assert solve('750063539 163676 194328\n') == '801789004\n'
    assert solve('3 1 3\n') == '3\n'
    assert solve('3 2 3\n') == '3\n'
    assert solve('1000000000 199999 200000\n') == '382492393\n'
    assert solve('981241785 36426 114575\n') == '173776972\n'
    assert solve('603202994 48772 90081\n') == '810092880\n'
    print('OK')

if __name__ == '__main__':
    main()
