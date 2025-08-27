import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 2\n1 1\n0 1\n2 3\n') == '3\n'
    assert solve('1023\n1 2\n1 0\n1 2\n1 1\n') == '-1\n'
    assert solve('1023\n1 2\n1 2\n1 2\n1 2\n') == '512\n'
    assert solve('2\n0 1\n1 0\n1 0\n0 1\n') == '-1\n'
    assert solve('17\n15 12\n15 12\n12 14\n1 11\n') == '-1\n'
    assert solve('29\n4 0\n1 1\n25 20\n16 0\n') == '170\n'
    assert solve('91\n9 64\n75 32\n60 81\n35 46\n') == '5\n'
    assert solve('91\n38 74\n66 10\n40 76\n17 13\n') == '-1\n'
    assert solve('100\n11 20\n99 31\n60 44\n45 64\n') == '3\n'
    assert solve('9999\n4879 6224\n63 7313\n4279 6583\n438 1627\n') == '4\n'
    assert solve('10000\n8681 4319\n9740 5980\n24 137\n462 7971\n') == '-1\n'
    assert solve('100000\n76036 94415\n34870 43365\n56647 26095\n88580 30995\n') == '5\n'
    assert solve('100000\n90861 77058\n96282 30306\n45940 25601\n17117 48287\n') == '-1\n'
    assert solve('1000000\n220036 846131\n698020 485511\n656298 242999\n766802 905433\n') == '5297\n'
    assert solve('1000000\n536586 435396\n748740 34356\n135075 790803\n547356 534911\n') == '9958\n'
    assert solve('1000000\n661647 690400\n864868 326304\n581148 452012\n327910 197092\n') == '1021\n'
    assert solve('1000000\n233404 949288\n893747 751429\n692094 57207\n674400 583468\n') == '-1\n'
    assert solve('1000000\n358465 242431\n977171 267570\n170871 616951\n711850 180241\n') == '-1\n'
    assert solve('1000000\n707719 502871\n60595 816414\n649648 143990\n525107 66615\n') == '-1\n'
    assert solve('999983\n192005 690428\n971158 641039\n974183 1882\n127579 312317\n') == '470479\n'
    print('OK')

if __name__ == '__main__':
    main()
