import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 50 2\n') == '1230\n'
    assert solve('1 2345 10\n') == '2750685\n'
    assert solve('101 154 2\n') == '2189\n'
    assert solve('427896435961371452 630581697708338740 1\n') == '716070897\n'
    assert solve('631407936591454868 864125387239952999 1\n') == '36080276\n'
    assert solve('1395 6977 1\n') == '22220\n'
    assert solve('1 999999999999999999 1\n') == '983438501\n'
    assert solve('99999999999999999 999999999999999999 1\n') == '58281903\n'
    assert solve('266540997167959147 266540997168158399 1\n') == '0\n'
    assert solve('39103072800020527 149197464503937853 2\n') == '652117623\n'
    assert solve('150023703387053981 698704065228345187 2\n') == '359774681\n'
    assert solve('2115 5821 2\n') == '953555\n'
    assert solve('1 999999999999999999 2\n') == '5400611\n'
    assert solve('99999999999999999 999999999999999999 2\n') == '425213690\n'
    assert solve('267367244641009867 267367244641757963 2\n') == '0\n'
    assert solve('873681750788412714 891185268154312782 3\n') == '662001527\n'
    assert solve('309910710656928853 892011507037428910 3\n') == '463439289\n'
    assert solve('4666 8243 3\n') == '11278019\n'
    assert solve('1 999999999999999999 3\n') == '885414096\n'
    assert solve('99999999999999999 999999999999999999 3\n') == '193997641\n'
    print('OK')

if __name__ == '__main__':
    main()
