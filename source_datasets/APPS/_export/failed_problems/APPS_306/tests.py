import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 5 8\n') == '2\n'
    assert solve('4 6 7 13\n') == '1\n'
    assert solve('233 233 10007 1\n') == '1\n'
    assert solve('338792 190248 339821 152634074578\n') == '449263\n'
    assert solve('629260 663548 739463 321804928248\n') == '434818\n'
    assert solve('656229 20757 818339 523535590429\n') == '639482\n'
    assert solve('1000002 1000002 1000003 1000000000000\n') == '999998\n'
    assert solve('345 2746 1000003 5000000\n') == '4\n'
    assert solve('802942 824238 836833 605503824329\n') == '723664\n'
    assert solve('1 1 2 880336470888\n') == '440168235444\n'
    assert solve('2 2 3 291982585081\n') == '97327528361\n'
    assert solve('699601 39672 1000003 391631540387\n') == '391905\n'
    assert solve('9 1 11 792412106895\n') == '72037464262\n'
    assert solve('85 535 541 680776274925\n') == '1258366493\n'
    assert solve('3153 4504 7919 903755230811\n') == '114124839\n'
    assert solve('10021 18448 20719 509684975746\n') == '24599907\n'
    assert solve('66634 64950 66889 215112576953\n') == '3215965\n'
    assert solve('585128 179390 836839 556227387547\n') == '664796\n'
    assert solve('299973 381004 1000003 140225320941\n') == '140481\n'
    assert solve('941641 359143 1000003 851964325687\n') == '851984\n'
    print('OK')

if __name__ == '__main__':
    main()
