import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3 2\n') == '1 2\n2 3\n1 4\n5 1\n'
    assert solve('8 5 2\n') == '-1\n'
    assert solve('8 4 2\n') == '4 8\n5 7\n2 3\n8 1\n2 1\n5 6\n1 5\n'
    assert solve('2 1 1\n') == '1 2\n'
    assert solve('10 3 3\n') == '1 2\n2 3\n3 4\n5 2\n6 2\n7 2\n8 2\n9 2\n10 2\n'
    assert solve('15 6 4\n') == '1 2\n2 3\n3 4\n4 5\n1 6\n6 7\n8 1\n9 1\n10 1\n11 1\n12 1\n13 1\n14 1\n15 1\n'
    assert solve('16 15 14\n') == '1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n10 11\n11 12\n12 13\n13 14\n14 15\n1 16\n'
    assert solve('1000 51 25\n') == '-1\n'
    assert solve('3 1 1\n') == '-1\n'
    assert solve('3 2 1\n') == '1 2\n1 3\n'
    assert solve('3 2 2\n') == '1 2\n2 3\n'
    assert solve('4 1 1\n') == '-1\n'
    assert solve('4 2 1\n') == '1 2\n1 3\n4 1\n'
    assert solve('4 2 2\n') == '1 2\n2 3\n4 2\n'
    assert solve('4 3 1\n') == '-1\n'
    assert solve('4 3 2\n') == '1 2\n2 3\n1 4\n'
    assert solve('4 3 3\n') == '1 2\n2 3\n3 4\n'
    assert solve('8 5 3\n') == '1 2\n2 3\n3 4\n1 5\n5 6\n7 1\n8 1\n'
    assert solve('20 19 19\n') == '1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n10 11\n11 12\n12 13\n13 14\n14 15\n15 16\n16 17\n17 18\n18 19\n19 20\n'
    assert solve('30 14 14\n') == '1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n10 11\n11 12\n12 13\n13 14\n14 15\n16 2\n17 2\n18 2\n19 2\n20 2\n21 2\n22 2\n23 2\n24 2\n25 2\n26 2\n27 2\n28 2\n29 2\n30 2\n'
    print('OK')

if __name__ == '__main__':
    main()
