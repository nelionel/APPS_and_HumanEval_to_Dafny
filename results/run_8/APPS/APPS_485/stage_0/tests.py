import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n0 0\n0 1\n0 2\n1 0\n1 1\n1 2\n2 0\n2 1\n2 2\n') == '1 1\n'
    assert solve('2\n0 0\n0 1\n0 2\n0 3\n1 0\n1 2\n2 0\n2 1\n2 2\n') == '0 3\n'
    assert solve('2\n5 14\n5 17\n25 43\n26 43\n32 41\n33 0\n38 0\n48 17\n48 30\n') == '32 41\n'
    assert solve('2\n17 44\n19 14\n19 25\n24 27\n32 1\n34 27\n38 1\n45 5\n45 12\n') == '17 44\n'
    assert solve('2\n1 2\n1 27\n1 45\n10 45\n28 48\n38 1\n44 1\n45 7\n45 26\n') == '28 48\n'
    assert solve('2\n2 27\n2 40\n9 44\n10 13\n12 1\n22 44\n26 13\n33 22\n33 36\n') == '12 1\n'
    assert solve('2\n0 30\n0 33\n18 1\n21 1\n31 47\n42 50\n49 16\n49 21\n49 50\n') == '31 47\n'
    assert solve('3\n1 3\n1 18\n1 41\n4 43\n12 1\n21 50\n27 1\n27 50\n33 1\n34 50\n50 6\n50 7\n50 26\n') == '4 43\n'
    assert solve('3\n8 18\n8 25\n8 31\n13 43\n14 43\n24 11\n33 43\n34 11\n37 11\n40 21\n40 28\n40 35\n44 38\n') == '44 38\n'
    assert solve('3\n9 8\n23 15\n23 19\n23 23\n27 30\n31 30\n37 30\n38 6\n39 6\n47 6\n47 16\n47 21\n47 25\n') == '9 8\n'
    assert solve('3\n10 9\n10 39\n10 40\n21 2\n26 40\n28 40\n41 38\n43 2\n45 2\n46 40\n48 4\n48 11\n48 33\n') == '41 38\n'
    assert solve('3\n8 7\n8 26\n8 27\n14 32\n15 7\n16 32\n17 7\n18 32\n24 36\n31 7\n33 12\n33 16\n33 28\n') == '24 36\n'
    assert solve('4\n22 8\n22 9\n22 14\n22 26\n22 32\n25 30\n30 5\n30 30\n32 30\n34 30\n39 5\n41 5\n47 5\n47 11\n47 20\n47 23\n47 25\n') == '22 32\n'
    assert solve('4\n5 15\n5 19\n5 28\n5 46\n9 6\n14 49\n22 6\n27 6\n27 49\n29 23\n32 6\n37 49\n45 49\n48 21\n48 33\n48 34\n48 48\n') == '29 23\n'
    assert solve('4\n3 7\n3 17\n3 18\n3 22\n8 2\n10 32\n15 32\n18 2\n21 25\n22 2\n28 32\n29 2\n29 32\n33 14\n33 18\n33 21\n33 26\n') == '21 25\n'
    assert solve('4\n0 41\n1 11\n1 17\n1 21\n1 40\n10 47\n19 3\n19 47\n27 3\n28 3\n35 3\n36 47\n42 47\n45 4\n45 24\n45 27\n45 41\n') == '0 41\n'
    assert solve('4\n3 0\n10 24\n10 36\n10 38\n10 47\n11 19\n18 50\n22 50\n23 19\n28 19\n29 50\n33 50\n35 19\n41 21\n41 25\n41 45\n41 47\n') == '3 0\n'
    assert solve('5\n7 3\n7 8\n7 18\n7 24\n7 29\n7 35\n8 35\n9 3\n14 35\n18 35\n22 35\n26 3\n26 13\n34 3\n34 35\n39 3\n39 5\n39 9\n39 10\n39 20\n39 26\n') == '26 13\n'
    assert solve('5\n0 4\n0 35\n0 36\n0 42\n0 43\n2 50\n3 50\n5 0\n20 0\n21 50\n23 5\n24 0\n28 0\n32 0\n38 50\n42 50\n50 3\n50 34\n50 37\n50 38\n50 44\n') == '23 5\n'
    assert solve('5\n7 20\n7 23\n7 30\n7 32\n7 43\n9 47\n14 10\n15 47\n18 10\n26 47\n27 10\n28 29\n29 10\n38 47\n41 10\n44 10\n44 20\n44 39\n44 41\n44 45\n44 47\n') == '28 29\n'
    print('OK')

if __name__ == '__main__':
    main()
