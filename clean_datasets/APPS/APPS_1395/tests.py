import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('521\n3\n') == '2\n'
    assert solve('1001\n5\n') == '0\n'
    assert solve('5678901234567890123456789\n10000\n') == '123\n'
    assert solve('552352155\n13\n') == '2\n'
    assert solve('11533077525260\n193983\n') == '22331\n'
    assert solve('15\n19\n') == '13\n'
    assert solve('2342341\n2342340\n') == '1\n'
    assert solve('12345\n12344\n') == '1\n'
    assert solve('23457\n23456\n') == '1\n'
    assert solve('79\n60847671\n') == '79\n'
    assert solve('456\n79575973\n') == '456\n'
    assert solve('1908\n86567928\n') == '1908\n'
    assert solve('30866\n55357692\n') == '30866\n'
    assert solve('980552\n32506042\n') == '298055\n'
    assert solve('4865180\n11799246\n') == '1804865\n'
    assert solve('63014535\n5261418\n') == '948834\n'
    assert solve('260597722\n10577910\n') == '38629\n'
    assert solve('8460711003592660299377170851036141857177105821455679225940496548902563144980707248030407967017317182\n13315371\n') == '16290\n'
    print('OK')

if __name__ == '__main__':
    main()
