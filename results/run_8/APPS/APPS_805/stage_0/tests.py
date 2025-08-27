import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 5\n2 8\n1 6\n') == '1\n'
    assert solve('3\n0 10\n1 5\n7 15\n') == '3\n'
    assert solve('1\n0 100\n') == '100\n'
    assert solve('2\n1 9\n1 9\n') == '0\n'
    assert solve('2\n1 9\n5 10\n') == '4\n'
    assert solve('2\n1 9\n3 5\n') == '6\n'
    assert solve('2\n3 5\n1 9\n') == '0\n'
    assert solve('10\n43 80\n39 75\n26 71\n4 17\n11 57\n31 42\n1 62\n9 19\n27 76\n34 53\n') == '4\n'
    assert solve('50\n33 35\n98 99\n1 2\n4 6\n17 18\n63 66\n29 30\n35 37\n44 45\n73 75\n4 5\n39 40\n92 93\n96 97\n23 27\n49 50\n2 3\n60 61\n43 44\n69 70\n7 8\n45 46\n21 22\n85 86\n48 49\n41 43\n70 71\n10 11\n27 28\n71 72\n6 7\n15 16\n46 47\n89 91\n54 55\n19 21\n86 87\n37 38\n77 82\n84 85\n54 55\n93 94\n45 46\n37 38\n75 76\n22 23\n50 52\n38 39\n1 2\n66 67\n') == '2\n'
    assert solve('2\n1 5\n7 9\n') == '4\n'
    assert solve('2\n1 5\n3 5\n') == '2\n'
    assert solve('2\n1 5\n1 2\n') == '3\n'
    assert solve('5\n5 10\n5 10\n5 10\n5 10\n5 10\n') == '0\n'
    assert solve('6\n1 99\n33 94\n68 69\n3 35\n93 94\n5 98\n') == '3\n'
    assert solve('11\n2 98\n63 97\n4 33\n12 34\n34 65\n23 31\n43 54\n82 99\n15 84\n23 52\n4 50\n') == '2\n'
    assert solve('10\n95 96\n19 20\n72 73\n1 2\n25 26\n48 49\n90 91\n22 23\n16 17\n16 17\n') == '1\n'
    assert solve('11\n1 100\n63 97\n4 33\n12 34\n34 65\n23 31\n43 54\n82 99\n15 84\n23 52\n4 50\n') == '4\n'
    assert solve('21\n0 100\n81 90\n11 68\n18 23\n75 78\n45 86\n37 58\n15 21\n40 98\n53 100\n10 70\n14 75\n1 92\n23 81\n13 66\n93 100\n6 34\n22 87\n27 84\n15 63\n54 91\n') == '1\n'
    assert solve('10\n60 66\n5 14\n1 3\n55 56\n70 87\n34 35\n16 21\n23 24\n30 31\n25 27\n') == '6\n'
    assert solve('40\n29 31\n22 23\n59 60\n70 71\n42 43\n13 15\n11 12\n64 65\n1 2\n62 63\n54 56\n8 9\n2 3\n53 54\n27 28\n48 49\n72 73\n17 18\n46 47\n18 19\n43 44\n39 40\n83 84\n63 64\n52 53\n33 34\n3 4\n24 25\n74 75\n0 1\n61 62\n68 69\n80 81\n5 6\n36 37\n81 82\n50 51\n66 67\n69 70\n20 21\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
