import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2 1\n') == '3\n'
    assert solve('3\n1 2\n3 2\n') == '11\n'
    assert solve('6\n1 5\n3 4\n6 1\n3 2\n3 1\n') == '296\n'
    assert solve('4\n4 3\n4 1\n4 2\n') == '33\n'
    assert solve('5\n4 1\n4 5\n1 2\n1 3\n') == '104\n'
    assert solve('7\n5 7\n2 5\n2 1\n1 6\n3 6\n4 1\n') == '1001\n'
    assert solve('8\n8 6\n7 4\n8 5\n2 7\n3 2\n5 2\n1 2\n') == '2807\n'
    assert solve('9\n3 1\n2 7\n9 2\n2 1\n6 9\n8 9\n9 5\n2 4\n') == '7160\n'
    assert solve('10\n2 8\n5 10\n3 4\n1 6\n3 9\n1 7\n4 8\n10 8\n1 8\n') == '24497\n'
    assert solve('20\n10 20\n11 8\n1 11\n10 7\n6 14\n17 15\n17 13\n10 1\n5 1\n19 13\n19 3\n17 1\n17 12\n16 18\n6 11\n18 8\n9 6\n4 13\n2 1\n') == '125985156\n'
    assert solve('50\n21 10\n30 22\n3 37\n37 32\n4 27\n18 7\n2 30\n29 19\n6 37\n12 39\n47 25\n41 49\n45 9\n25 48\n16 14\n9 7\n33 28\n3 31\n34 16\n35 37\n27 40\n45 16\n29 44\n16 15\n26 15\n1 12\n2 13\n15 21\n43 14\n9 33\n44 15\n46 1\n38 5\n15 5\n1 32\n42 35\n20 27\n23 8\n1 16\n15 17\n36 50\n13 8\n49 45\n11 2\n24 4\n36 15\n15 30\n16 4\n25 37\n') == '120680112\n'
    assert solve('4\n1 2\n2 3\n3 4\n') == '36\n'
    assert solve('9\n3 6\n5 2\n5 8\n9 5\n1 3\n4 9\n7 4\n2 3\n') == '8789\n'
    assert solve('10\n1 10\n7 1\n6 2\n1 3\n8 4\n1 9\n1 4\n1 6\n5 1\n') == '21234\n'
    assert solve('10\n4 3\n2 6\n10 1\n5 7\n5 8\n10 6\n5 9\n9 3\n2 9\n') == '27128\n'
    assert solve('11\n1 3\n1 8\n1 10\n9 2\n1 11\n1 4\n2 6\n5 1\n7 1\n1 2\n') == '57350\n'
    assert solve('11\n5 1\n4 7\n8 11\n2 6\n3 6\n2 10\n4 10\n5 4\n11 9\n6 11\n') == '76748\n'
    assert solve('12\n1 9\n11 1\n1 7\n8 1\n2 1\n5 12\n1 6\n1 12\n3 12\n4 12\n12 10\n') == '151928\n'
    assert solve('12\n8 12\n2 4\n10 11\n6 9\n1 3\n7 12\n11 12\n8 4\n7 9\n5 3\n5 6\n') == '279335\n'
    assert solve('9\n8 1\n1 4\n1 5\n6 1\n2 1\n3 1\n9 1\n7 1\n') == '6815\n'
    print('OK')

if __name__ == '__main__':
    main()
