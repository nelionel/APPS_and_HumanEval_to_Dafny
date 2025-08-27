import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1\n4 5\n5 11\n') == 'YES\nYES\nNO\n'
    assert solve('50\n1 1\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n1 9\n1 10\n2 1\n2 2\n2 3\n2 4\n2 5\n2 6\n2 7\n2 8\n2 9\n2 10\n3 1\n3 2\n3 3\n3 4\n3 5\n3 6\n3 7\n3 8\n3 9\n3 10\n4 1\n4 2\n4 3\n4 4\n4 5\n4 6\n4 7\n4 8\n4 9\n4 10\n5 1\n5 2\n5 3\n5 4\n5 5\n5 6\n5 7\n5 8\n5 9\n5 10\n') == 'YES\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nYES\nYES\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nYES\nYES\nYES\nYES\nNO\nNO\nNO\nNO\nNO\nNO\nYES\nYES\nYES\nYES\nYES\nYES\nNO\nNO\nNO\nNO\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nNO\n'
    assert solve('3\n99999999 1000000000\n99999999 1000000000\n99999999 1000000000\n') == 'YES\nYES\nYES\n'
    assert solve('50\n17 81\n19 100\n23 144\n25 169\n29 225\n31 256\n32 271\n32 272\n33 289\n35 324\n37 361\n39 400\n41 441\n43 484\n46 551\n47 576\n49 625\n50 649\n50 650\n51 676\n53 729\n55 784\n57 841\n59 900\n65 1089\n67 1156\n68 1189\n68 1190\n69 1225\n70 1259\n70 1260\n71 1296\n73 1369\n77 1521\n79 1600\n83 1764\n85 1849\n86 1891\n86 1892\n87 1936\n89 2025\n91 2116\n95 2304\n97 2401\n98 2449\n98 2450\n99 2500\n100 2549\n100 2550\n101 2601\n') == 'YES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\n'
    assert solve('1\n1000000000 99000000\n') == 'YES\n'
    assert solve('1\n99999999 1000000000\n') == 'YES\n'
    assert solve('1\n1000000000 1000000\n') == 'YES\n'
    assert solve('1\n1000000000 1000000000\n') == 'YES\n'
    assert solve('17\n3 4\n1 1\n2 2\n3 3\n9 3\n1 4\n2 3\n4 6\n1 4\n2 7\n100 10123\n9999 99999\n9998 100000\n9992 91239129\n12938192 19238999\n12313 9283198\n999999 9999999\n') == 'YES\nYES\nYES\nYES\nYES\nNO\nNO\nYES\nNO\nNO\nNO\nYES\nYES\nNO\nYES\nYES\nYES\n'
    assert solve('5\n1000000000 1000000000\n1000000000 1000000000\n1000000000 1000000000\n1000000000 1000000000\n1000000000 1000000000\n') == 'YES\nYES\nYES\nYES\nYES\n'
    assert solve('1\n545454545 555555555\n') == 'YES\n'
    assert solve('1\n50115 50111\n') == 'YES\n'
    assert solve('1\n801979795 315634015\n') == 'YES\n'
    assert solve('3\n43 483\n43 484\n43 485\n') == 'YES\nYES\nNO\n'
    assert solve('1\n999999999 1000000000\n') == 'YES\n'
    assert solve('1\n100000000 100000000\n') == 'YES\n'
    assert solve('1\n1000000000 1\n') == 'YES\n'
    assert solve('1\n653333972 862934075\n') == 'YES\n'
    assert solve('1\n1907 910084\n') == 'YES\n'
    assert solve('1\n7 16\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
