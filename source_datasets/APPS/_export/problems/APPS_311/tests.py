import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 4 4 2 1\n') == 'YES'
    assert solve('1 6 6 2 1 1\n') == 'NO'
    assert solve('4 1 7 4 1 2\n') == 'YES'
    assert solve('749 864 931 266 94 891\n') == 'NO'
    assert solve('719 137 307 244 724 777\n') == 'NO'
    assert solve('608 11 980 338 208 78\n') == 'YES'
    assert solve('571 695 153 288 64 421\n') == 'NO'
    assert solve('837 544 703 808 549 694\n') == 'YES'
    assert solve('271 634 606 95 39 523\n') == 'YES'
    assert solve('1000 999 1000 1000 1000 1000\n') == 'NO'
    assert solve('236 250 259 597 178 591\n') == 'NO'
    assert solve('385 943 507 478 389 735\n') == 'NO'
    assert solve('559 540 735 635 58 252\n') == 'NO'
    assert solve('500 922 443 965 850 27\n') == 'NO'
    assert solve('995 584 903 362 290 971\n') == 'NO'
    assert solve('494 475 456 962 297 450\n') == 'NO'
    assert solve('866 870 898 979 30 945\n') == 'YES'
    assert solve('602 375 551 580 466 704\n') == 'YES'
    assert solve('76 499 93 623 595 576\n') == 'YES'
    assert solve('256 45 584 731 281 927\n') == 'YES'
    print('OK')

if __name__ == '__main__':
    main()
