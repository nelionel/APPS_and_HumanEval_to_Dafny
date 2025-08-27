import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 1 1\n') == '1\n'
    assert solve('1 2 1 2\n') == '2\n'
    assert solve('485 117 386829368 748204956\n') == '735420370\n'
    assert solve('564 558 305171115 960941497\n') == '880111542\n'
    assert solve('692 210 44175861 843331069\n') == '714028205\n'
    assert solve('741 806 424647372 965259389\n') == '861647194\n'
    assert solve('461 650 18427925 104278996\n') == '936348652\n'
    assert solve('589 790 462465375 766499149\n') == '374887989\n'
    assert solve('13 635 761278633 941090619\n') == '893955177\n'
    assert solve('140 713 711390561 727285861\n') == '641355762\n'
    assert solve('494587372 852064625 134519483 167992226\n') == '552905694\n'
    assert solve('672670796 425613469 728300037 940234946\n') == '779704132\n'
    assert solve('850754220 853938121 172337487 490664825\n') == '237240423\n'
    assert solve('28837644 722454262 471150744 905552093\n') == '740846915\n'
    assert solve('911953772 296003106 210155490 889555498\n') == '225799480\n'
    assert solve('795069900 869551950 803936044 964554424\n') == '884379548\n'
    assert solve('268120620 443100795 102749301 604856694\n') == '834319192\n'
    assert solve('151236748 16649639 841754047 855153000\n') == '108988868\n'
    assert solve('329320172 739941588 435534601 986184053\n') == '425887732\n'
    assert solve('1000000000 1 1000000000 1000000000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
