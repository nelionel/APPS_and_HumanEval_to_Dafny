import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13\n12\n') == '12'
    assert solve('16\n11311\n') == '475'
    assert solve('20\n999\n') == '3789'
    assert solve('17\n2016\n') == '594'
    assert solve('1000\n1001\n') == '100001'
    assert solve('1000\n1000\n') == '100000'
    assert solve('2\n110111100000101101101011001110100111011001000000000000000000\n') == '1000000000000000000'
    assert solve('500\n29460456244280453288\n') == '467528530570226788'
    assert solve('1000000000\n17289468142098080\n') == '17289468142098080'
    assert solve('123\n7719\n') == '9490'
    assert solve('25\n2172214240\n') == '26524975'
    assert solve('2\n1110110101111000010001011110101001011001110000000010111010\n') == '267367244641009850'
    assert solve('3\n1210020121011022121222022012121212020\n') == '268193483524125978'
    assert solve('4\n32323300000100133222012211322\n') == '269019726702209402'
    assert solve('5\n4230423222300004320404110\n') == '269845965585325530'
    assert solve('6\n20201051430024130310350\n') == '270672213058376250'
    assert solve('7\n325503632564034033331\n') == '271498451941492378'
    assert solve('8\n17073735641412635372\n') == '272324690824608506'
    assert solve('9\n1733607167155630041\n') == '273150934002691930'
    assert solve('10\n996517375802030516\n') == '996517375802030516'
    print('OK')

if __name__ == '__main__':
    main()
