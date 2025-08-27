import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 9 1\n1 2\n1 3\n2 3\n1 5\n5 6\n6 1\n1 8\n9 8\n7 1\n') == '3\n'
    assert solve('5 4 5\n1 2\n2 3\n3 4\n4 1\n') == '1\n'
    assert solve('5000 0 2956\n') == '4999\n'
    assert solve('2 0 2\n') == '1\n'
    assert solve('2 1 1\n1 2\n') == '0\n'
    assert solve('2 1 2\n1 2\n') == '1\n'
    assert solve('2 2 2\n1 2\n2 1\n') == '0\n'
    assert solve('5000 2 238\n3212 238\n238 3212\n') == '4998\n'
    assert solve('5000 2 3810\n3225 1137\n1137 3225\n') == '4998\n'
    assert solve('100 1 30\n69 81\n') == '98\n'
    assert solve('500 1 209\n183 107\n') == '498\n'
    assert solve('1000 1 712\n542 916\n') == '998\n'
    assert solve('39 40 38\n4 8\n24 28\n16 17\n7 25\n4 29\n34 35\n16 24\n21 10\n23 36\n36 14\n28 16\n34 19\n15 21\n22 38\n22 37\n37 27\n28 33\n3 29\n32 22\n12 30\n9 15\n5 19\n23 27\n19 17\n25 17\n24 11\n39 10\n6 20\n16 6\n3 18\n34 21\n15 38\n11 19\n11 3\n32 4\n15 13\n16 11\n11 7\n33 7\n3 33\n') == '12\n'
    assert solve('8 8 1\n3 2\n3 4\n4 5\n5 3\n6 4\n6 7\n7 8\n8 6\n') == '1\n'
    assert solve('7 7 1\n2 3\n4 2\n7 4\n5 7\n4 5\n4 6\n6 4\n') == '1\n'
    assert solve('2333 1 1\n1 2\n') == '2331\n'
    assert solve('7 4 2\n1 2\n3 4\n5 6\n7 1\n') == '3\n'
    assert solve('1 0 1\n') == '0\n'
    assert solve('9 9 1\n2 3\n3 4\n4 5\n6 2\n7 6\n8 7\n6 8\n5 9\n9 2\n') == '1\n'
    assert solve('30 30 29\n29 9\n1 3\n15 5\n14 24\n7 18\n17 12\n5 9\n22 7\n26 20\n7 29\n8 2\n10 12\n17 18\n17 24\n8 12\n23 28\n10 15\n18 2\n29 13\n25 29\n9 2\n7 13\n11 5\n19 26\n10 5\n25 5\n20 10\n5 26\n24 23\n22 8\n') == '13\n'
    print('OK')

if __name__ == '__main__':
    main()
