import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 2\n') == '2\n'
    assert solve('20190929 1605\n') == '363165664\n'
    assert solve('947 987654321987654321\n') == '593574252\n'
    assert solve('2 1\n') == '1\n'
    assert solve('1000000000 1000000000000000000\n') == '997440007\n'
    assert solve('688829161 296569860304026304\n') == '388155331\n'
    assert solve('666010979 443570624148538441\n') == '886507301\n'
    assert solve('62459 243660471368579\n') == '842535934\n'
    assert solve('7946761 48034259999420806\n') == '286862630\n'
    assert solve('651423529 424352614134813841\n') == '408736200\n'
    assert solve('9 188\n') == '954137859\n'
    assert solve('670514203 852730801385798525\n') == '355832385\n'
    assert solve('610455946 416624575433175279\n') == '338494046\n'
    assert solve('49 79792266297612001\n') == '444608448\n'
    assert solve('3 450283905890997363\n') == '137055211\n'
    assert solve('46957 103538299629493\n') == '516798047\n'
    assert solve('732253291 788822690846812980\n') == '73304767\n'
    assert solve('97073 914735122128017\n') == '829607048\n'
    assert solve('17282811 699905460125739623\n') == '59360995\n'
    assert solve('181 6364290927201661\n') == '475029602\n'
    print('OK')

if __name__ == '__main__':
    main()
