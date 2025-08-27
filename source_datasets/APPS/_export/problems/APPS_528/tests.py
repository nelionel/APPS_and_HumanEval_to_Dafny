import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 3\n3 4\n1 4\n') == 'YES\n'
    assert solve('4 4\n3 1\n2 3\n3 4\n1 2\n') == 'NO\n'
    assert solve('10 4\n4 3\n5 10\n8 9\n1 2\n') == 'YES\n'
    assert solve('3 2\n1 2\n2 3\n') == 'NO\n'
    assert solve('3 0\n') == 'YES\n'
    assert solve('15 42\n8 1\n3 14\n7 14\n12 3\n7 9\n6 7\n6 12\n14 12\n3 10\n10 14\n6 3\n3 13\n13 10\n7 12\n7 2\n6 10\n11 4\n9 3\n8 4\n7 3\n2 3\n2 10\n9 13\n2 14\n6 14\n13 2\n1 4\n13 6\n7 10\n13 14\n12 10\n13 7\n12 2\n9 10\n13 12\n2 6\n9 14\n6 9\n12 9\n11 1\n2 9\n11 8\n') == 'YES\n'
    assert solve('20 80\n17 4\n10 1\n11 10\n17 7\n15 10\n14 15\n13 1\n18 13\n3 13\n12 7\n9 13\n10 12\n14 12\n18 11\n4 7\n10 13\n11 3\n19 8\n14 7\n10 17\n14 3\n7 11\n11 14\n19 5\n10 14\n15 17\n3 1\n9 10\n11 1\n4 1\n11 4\n9 1\n12 3\n13 7\n1 14\n11 12\n7 1\n9 12\n18 15\n17 3\n7 15\n4 10\n7 18\n7 9\n12 17\n14 18\n3 18\n18 17\n9 15\n14 4\n14 9\n9 18\n12 4\n7 10\n15 4\n4 18\n15 13\n1 12\n7 3\n13 11\n4 13\n5 8\n12 18\n12 15\n17 9\n11 15\n3 10\n18 10\n4 3\n15 3\n13 12\n9 4\n9 11\n14 17\n13 17\n3 9\n13 14\n1 17\n15 1\n17 11\n') == 'NO\n'
    assert solve('99 26\n64 17\n48 70\n71 50\n3 50\n9 60\n61 64\n53 50\n25 12\n3 71\n71 53\n3 53\n65 70\n9 25\n9 12\n59 56\n39 60\n64 69\n65 94\n70 94\n25 60\n60 12\n94 48\n17 69\n61 17\n65 48\n61 69\n') == 'NO\n'
    assert solve('3 1\n1 2\n') == 'YES\n'
    assert solve('3 2\n3 2\n1 3\n') == 'NO\n'
    assert solve('3 3\n2 3\n1 2\n1 3\n') == 'YES\n'
    assert solve('4 2\n4 1\n2 1\n') == 'NO\n'
    assert solve('4 3\n3 1\n2 1\n3 2\n') == 'YES\n'
    assert solve('5 9\n1 2\n5 1\n3 1\n1 4\n2 4\n5 3\n5 4\n2 3\n5 2\n') == 'NO\n'
    assert solve('10 5\n9 5\n1 2\n6 8\n6 3\n10 6\n') == 'NO\n'
    assert solve('10 8\n10 7\n9 7\n5 7\n6 8\n3 5\n8 10\n3 4\n7 8\n') == 'NO\n'
    assert solve('10 20\n8 2\n8 3\n1 8\n9 5\n2 4\n10 1\n10 5\n7 5\n7 8\n10 7\n6 5\n3 7\n1 9\n9 8\n7 2\n2 10\n2 1\n6 4\n9 7\n4 3\n') == 'NO\n'
    assert solve('150000 10\n62562 50190\n48849 60549\n139470 18456\n21436 25159\n66845 120884\n99972 114453\n11631 99153\n62951 134848\n78114 146050\n136760 131762\n') == 'YES\n'
    assert solve('150000 0\n') == 'YES\n'
    assert solve('4 4\n1 2\n2 3\n3 4\n1 4\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
