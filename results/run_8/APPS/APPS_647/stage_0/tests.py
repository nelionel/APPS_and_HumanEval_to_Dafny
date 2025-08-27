import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nLLRLLL\n') == '1 4\n2 5\n6 3\n'
    assert solve('4\nRRLL\n') == '3 1\n4 2\n'
    assert solve('4\nLLRR\n') == '1 3\n2 4\n'
    assert solve('6\nRLLRRL\n') == '1 4\n2 5\n3 6\n'
    assert solve('8\nLRLRLLLR\n') == '1 5\n6 2\n3 7\n4 8\n'
    assert solve('10\nRLLRLRRRLL\n') == '1 6\n2 7\n3 8\n9 4\n5 10\n'
    assert solve('12\nLRRRRRLRRRRL\n') == '1 7\n2 8\n3 9\n4 10\n5 11\n12 6\n'
    assert solve('14\nRLLRLLLLRLLLRL\n') == '8 1\n2 9\n3 10\n11 4\n5 12\n6 13\n7 14\n'
    assert solve('16\nLLLRRRLRRLLRRLLL\n') == '1 9\n2 10\n3 11\n4 12\n5 13\n14 6\n7 15\n16 8\n'
    assert solve('18\nRRRLLLLRRRLRLRLLRL\n') == '1 10\n11 2\n3 12\n4 13\n5 14\n6 15\n7 16\n8 17\n18 9\n'
    assert solve('20\nRLRLLRLRRLLRRRRRRLRL\n') == '11 1\n2 12\n3 13\n4 14\n5 15\n6 16\n7 17\n18 8\n9 19\n10 20\n'
    assert solve('22\nRLLLRLLLRRLRRRLRLLLLLL\n') == '1 12\n2 13\n3 14\n4 15\n5 16\n6 17\n7 18\n8 19\n20 9\n21 10\n11 22\n'
    assert solve('24\nLRRRLRLLRLRRRRLLLLRRLRLR\n') == '1 13\n2 14\n15 3\n16 4\n5 17\n18 6\n7 19\n8 20\n21 9\n10 22\n23 11\n12 24\n'
    assert solve('26\nRLRRLLRRLLRLRRLLRLLRRLRLRR\n') == '1 14\n2 15\n16 3\n4 17\n5 18\n6 19\n7 20\n8 21\n9 22\n10 23\n24 11\n12 25\n13 26\n'
    assert solve('28\nLLLRRRRRLRRLRRRLRLRLRRLRLRRL\n') == '1 15\n2 16\n3 17\n18 4\n5 19\n20 6\n7 21\n8 22\n9 23\n10 24\n25 11\n12 26\n13 27\n28 14\n'
    assert solve('30\nLRLLRLRRLLRLRLLRRRRRLRLRLRLLLL\n') == '1 16\n2 17\n3 18\n4 19\n5 20\n6 21\n7 22\n23 8\n9 24\n10 25\n11 26\n12 27\n28 13\n14 29\n15 30\n'
    assert solve('32\nRLRLLRRLLRRLRLLRLRLRLLRLRRRLLRRR\n') == '17 1\n2 18\n19 3\n4 20\n5 21\n22 6\n7 23\n8 24\n9 25\n10 26\n11 27\n12 28\n29 13\n14 30\n15 31\n16 32\n'
    assert solve('34\nLRRLRLRLLRRRRLLRLRRLRRLRLRRLRRRLLR\n') == '1 18\n2 19\n20 3\n4 21\n5 22\n6 23\n7 24\n8 25\n9 26\n10 27\n28 11\n12 29\n13 30\n14 31\n15 32\n33 16\n17 34\n'
    assert solve('36\nRRLLLRRRLLLRRLLLRRLLRLLRLRLLRLRLRLLL\n') == '19 1\n20 2\n3 21\n4 22\n5 23\n6 24\n25 7\n8 26\n9 27\n10 28\n11 29\n30 12\n13 31\n14 32\n15 33\n16 34\n35 17\n36 18\n'
    assert solve('38\nLLRRRLLRRRLRRLRLRRLRRLRLRLLRRRRLLLLRLL\n') == '1 20\n2 21\n22 3\n4 23\n24 5\n6 25\n7 26\n27 8\n9 28\n10 29\n11 30\n12 31\n32 13\n14 33\n34 15\n16 35\n17 36\n37 18\n19 38\n'
    print('OK')

if __name__ == '__main__':
    main()
