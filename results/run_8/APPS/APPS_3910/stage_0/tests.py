import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 4\n2 5\n3 6\n') == '1 2\n2 1\n1 2\n'
    assert solve('6\n3 2\n5 11\n7 12\n6 9\n8 4\n1 10\n') == '1 2\n1 2\n2 1\n2 1\n1 2\n1 2\n'
    assert solve('19\n30 27\n6 38\n10 28\n20 5\n14 18\n32 2\n36 29\n12 1\n31 24\n15 4\n35 11\n3 7\n21 17\n25 19\n16 8\n23 22\n37 33\n13 9\n34 26\n') == '1 2\n2 1\n2 1\n2 1\n1 2\n1 2\n1 2\n2 1\n2 1\n1 2\n2 1\n1 2\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n'
    assert solve('4\n4 2\n6 8\n5 1\n3 7\n') == '1 2\n1 2\n2 1\n2 1\n'
    assert solve('17\n11 12\n17 22\n34 7\n3 1\n5 24\n18 20\n27 30\n16 33\n23 21\n19 4\n2 15\n29 28\n9 8\n13 25\n6 10\n32 26\n31 14\n') == '1 2\n1 2\n2 1\n2 1\n2 1\n2 1\n1 2\n2 1\n2 1\n2 1\n2 1\n1 2\n1 2\n1 2\n1 2\n2 1\n1 2\n'
    assert solve('19\n10 7\n9 17\n21 30\n36 8\n14 11\n25 24\n1 23\n38 33\n4 20\n3 37\n27 5\n28 19\n22 2\n6 34\n12 15\n31 32\n35 13\n16 29\n18 26\n') == '1 2\n2 1\n2 1\n2 1\n1 2\n2 1\n1 2\n1 2\n2 1\n1 2\n2 1\n1 2\n1 2\n2 1\n1 2\n1 2\n1 2\n1 2\n2 1\n'
    assert solve('17\n17 31\n11 23\n34 22\n24 8\n4 1\n7 14\n20 27\n3 19\n12 26\n32 25\n28 18\n16 29\n21 9\n6 2\n33 30\n5 13\n10 15\n') == '1 2\n1 2\n2 1\n1 2\n2 1\n1 2\n1 2\n1 2\n2 1\n1 2\n1 2\n2 1\n2 1\n1 2\n1 2\n2 1\n2 1\n'
    assert solve('6\n2 7\n5 9\n12 8\n1 4\n3 6\n10 11\n') == '2 1\n1 2\n1 2\n1 2\n1 2\n1 2\n'
    assert solve('8\n10 3\n2 16\n14 13\n5 15\n1 7\n11 8\n6 4\n12 9\n') == '1 2\n2 1\n2 1\n1 2\n1 2\n2 1\n2 1\n1 2\n'
    assert solve('4\n2 8\n3 5\n4 7\n1 6\n') == '2 1\n2 1\n1 2\n1 2\n'
    assert solve('2\n2 3\n1 4\n') == '2 1\n1 2\n'
    assert solve('15\n16 22\n4 17\n27 3\n23 24\n18 20\n15 21\n9 7\n2 28\n29 19\n8 30\n14 10\n6 26\n25 11\n12 1\n13 5\n') == '2 1\n2 1\n2 1\n1 2\n2 1\n1 2\n1 2\n2 1\n1 2\n1 2\n1 2\n2 1\n2 1\n2 1\n2 1\n'
    assert solve('10\n19 6\n8 2\n15 18\n17 14\n16 7\n20 10\n5 1\n13 3\n9 12\n11 4\n') == '2 1\n1 2\n2 1\n2 1\n1 2\n1 2\n2 1\n2 1\n1 2\n1 2\n'
    assert solve('9\n12 7\n10 15\n16 14\n2 4\n1 17\n6 9\n8 3\n13 5\n11 18\n') == '1 2\n2 1\n2 1\n2 1\n1 2\n2 1\n1 2\n2 1\n2 1\n'
    assert solve('7\n3 14\n7 4\n13 10\n11 8\n6 1\n5 9\n2 12\n') == '2 1\n2 1\n2 1\n2 1\n2 1\n1 2\n2 1\n'
    assert solve('6\n2 11\n7 1\n12 8\n4 10\n3 9\n5 6\n') == '2 1\n2 1\n2 1\n2 1\n1 2\n1 2\n'
    assert solve('8\n13 6\n10 5\n1 12\n11 15\n7 16\n4 14\n9 2\n8 3\n') == '1 2\n2 1\n1 2\n1 2\n2 1\n1 2\n1 2\n1 2\n'
    assert solve('8\n16 5\n10 15\n8 11\n2 14\n6 4\n7 3\n1 13\n9 12\n') == '1 2\n1 2\n1 2\n2 1\n1 2\n2 1\n1 2\n2 1\n'
    assert solve('7\n10 14\n4 6\n1 11\n7 2\n9 8\n5 13\n3 12\n') == '2 1\n1 2\n1 2\n1 2\n1 2\n1 2\n2 1\n'
    assert solve('5\n2 5\n10 9\n1 6\n3 8\n4 7\n') == '2 1\n2 1\n1 2\n1 2\n2 1\n'
    print('OK')

if __name__ == '__main__':
    main()
