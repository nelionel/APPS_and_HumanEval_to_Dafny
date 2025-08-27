import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3\n') == '7'
    assert solve('5 14\n') == '105'
    assert solve('88005553535 99999999999\n') == '761141116'
    assert solve('1 1000000000000000000\n') == '724824772'
    assert solve('1 1\n') == '1'
    assert solve('1000000000000000000 1000000000000000000\n') == '975735772'
    assert solve('707992299833239702 823650821768525121\n') == '69962460'
    assert solve('4 938109031727472839\n') == '220366485'
    assert solve('1 15\n') == '135'
    assert solve('31 32\n') == '63'
    assert solve('83 402908796418729484\n') == '94558013'
    assert solve('7 515369014347518317\n') == '207784181'
    assert solve('89 573300466228828028\n') == '136047880'
    assert solve('77 35400606000902437\n') == '144605114'
    assert solve('89 401221084162832590\n') == '240772492'
    assert solve('110132820763723554 347999721032847655\n') == '416849587'
    assert solve('344719938937955218 881301645881541177\n') == '901594724'
    assert solve('635978584340918932 834420611888682362\n') == '481130628'
    assert solve('368832015800862643 959710835602923836\n') == '380949759'
    assert solve('5395748081576952 729478239858216626\n') == '604591615'
    print('OK')

if __name__ == '__main__':
    main()
