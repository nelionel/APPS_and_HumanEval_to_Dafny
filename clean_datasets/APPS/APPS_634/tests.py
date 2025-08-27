import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n1 1\n') == 'WIN\n'
    assert solve('12 2\n4 1\n8 1\n') == 'WIN\n'
    assert solve('1 1\n1 2\n') == 'LOSE\n'
    assert solve('4 0\n') == 'LOSE\n'
    assert solve('100 44\n41 1\n13 1\n52 1\n83 1\n64 2\n86 2\n12 1\n77 1\n100 2\n97 2\n58 1\n33 2\n8 1\n72 2\n2 1\n88 1\n50 2\n4 1\n18 1\n36 2\n46 2\n57 1\n29 2\n22 1\n75 2\n44 2\n80 2\n84 1\n62 1\n42 1\n94 1\n96 2\n31 2\n45 2\n10 2\n17 1\n5 1\n53 1\n98 2\n21 1\n82 1\n15 1\n68 2\n91 1\n') == 'WIN\n'
    assert solve('18 4\n6 2\n10 2\n13 1\n12 1\n') == 'WIN\n'
    assert solve('24 8\n3 1\n15 1\n24 2\n7 1\n13 2\n18 2\n5 1\n1 2\n') == 'LOSE\n'
    assert solve('5 2\n3 2\n4 2\n') == 'WIN\n'
    assert solve('10 2\n5 2\n7 1\n') == 'WIN\n'
    assert solve('20 3\n18 1\n2 1\n15 2\n') == 'WIN\n'
    assert solve('30 4\n11 2\n8 2\n21 1\n23 1\n') == 'WIN\n'
    assert solve('40 6\n23 1\n19 1\n14 2\n28 1\n15 2\n17 1\n') == 'WIN\n'
    assert solve('50 3\n28 1\n25 2\n23 2\n') == 'LOSE\n'
    assert solve('60 3\n35 1\n29 1\n26 2\n') == 'LOSE\n'
    assert solve('70 3\n36 1\n47 1\n25 2\n') == 'WIN\n'
    assert solve('80 11\n58 1\n30 1\n20 2\n66 1\n78 2\n56 2\n28 1\n38 1\n62 1\n4 1\n41 2\n') == 'LOSE\n'
    assert solve('90 10\n20 2\n17 1\n61 2\n18 1\n38 2\n28 1\n33 1\n26 2\n74 2\n72 1\n') == 'WIN\n'
    assert solve('91 18\n27 1\n70 1\n43 2\n38 2\n72 1\n34 1\n15 1\n14 1\n25 1\n63 2\n52 1\n16 1\n49 1\n77 2\n79 1\n32 2\n73 1\n57 2\n') == 'WIN\n'
    assert solve('92 8\n25 2\n48 1\n68 1\n42 1\n47 1\n46 1\n54 2\n39 2\n') == 'WIN\n'
    assert solve('93 5\n40 2\n45 2\n43 2\n37 2\n56 1\n') == 'WIN\n'
    print('OK')

if __name__ == '__main__':
    main()
