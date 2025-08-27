import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10\n20\n30\n') == 'YES\n'
    assert solve('3\n10\n10\n10\n') == 'NO\n'
    assert solve('3\n120\n120\n120\n') == 'YES\n'
    assert solve('10\n151\n172\n68\n9\n8\n1\n18\n116\n59\n117\n') == 'NO\n'
    assert solve('11\n121\n62\n66\n177\n5\n173\n16\n31\n80\n31\n54\n') == 'YES\n'
    assert solve('12\n16\n27\n65\n54\n154\n90\n23\n135\n102\n42\n17\n173\n') == 'YES\n'
    assert solve('15\n68\n97\n79\n11\n88\n144\n139\n77\n90\n157\n102\n170\n1\n147\n70\n') == 'YES\n'
    assert solve('9\n1\n2\n4\n8\n16\n32\n64\n128\n76\n') == 'NO\n'
    assert solve('10\n1\n1\n2\n4\n8\n16\n32\n64\n128\n76\n') == 'YES\n'
    assert solve('1\n180\n') == 'NO\n'
    assert solve('1\n1\n') == 'NO\n'
    assert solve('2\n180\n180\n') == 'YES\n'
    assert solve('15\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n') == 'NO\n'
    assert solve('15\n24\n24\n24\n24\n24\n24\n24\n24\n24\n24\n24\n24\n24\n24\n24\n') == 'YES\n'
    assert solve('8\n1\n2\n4\n8\n16\n32\n64\n128\n') == 'NO\n'
    assert solve('10\n1\n1\n3\n3\n9\n9\n27\n27\n81\n81\n') == 'YES\n'
    assert solve('11\n1\n1\n3\n3\n9\n9\n27\n27\n81\n81\n117\n') == 'NO\n'
    assert solve('9\n1\n2\n4\n8\n16\n32\n64\n128\n104\n') == 'NO\n'
    assert solve('12\n1\n1\n2\n5\n5\n10\n25\n25\n50\n125\n125\n110\n') == 'YES\n'
    assert solve('3\n11\n6\n7\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
