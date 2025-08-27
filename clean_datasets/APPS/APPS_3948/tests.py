import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('14 2\n1 4\n2 4\n3 4\n4 13\n10 5\n11 5\n12 5\n14 5\n5 13\n6 7\n8 6\n13 6\n9 6\n') == 'Yes\n'
    assert solve('3 1\n1 3\n2 3\n') == 'No\n'
    assert solve('16 2\n1 12\n2 12\n3 12\n4 13\n5 13\n6 13\n7 14\n8 14\n9 15\n10 15\n11 15\n12 16\n13 16\n14 16\n15 16\n') == 'No\n'
    assert solve('13 2\n7 5\n10 11\n5 12\n1 2\n10 7\n2 6\n10 4\n9 5\n13 10\n2 8\n3 10\n2 7\n') == 'No\n'
    assert solve('2 1\n1 2\n') == 'No\n'
    assert solve('13 1000000000\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n1 9\n1 10\n1 11\n1 12\n1 13\n') == 'No\n'
    assert solve('4 1\n2 3\n4 2\n1 2\n') == 'Yes\n'
    assert solve('7 1\n1 2\n1 3\n1 4\n5 1\n1 6\n1 7\n') == 'Yes\n'
    assert solve('14 1\n1 4\n2 4\n3 4\n4 13\n10 5\n11 5\n12 5\n14 5\n5 13\n6 7\n8 6\n13 6\n9 6\n') == 'No\n'
    assert solve('14 3\n1 4\n2 4\n3 4\n4 13\n10 5\n11 5\n12 5\n14 5\n5 13\n6 7\n8 6\n13 6\n9 6\n') == 'No\n'
    assert solve('13 2\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n1 9\n1 10\n1 11\n1 12\n1 13\n') == 'No\n'
    assert solve('8 1\n8 2\n2 5\n5 1\n7 2\n2 4\n3 5\n5 6\n') == 'No\n'
    assert solve('8 2\n8 2\n2 5\n5 1\n7 2\n2 4\n3 5\n5 6\n') == 'No\n'
    assert solve('2 1\n2 1\n') == 'No\n'
    assert solve('5 1\n4 1\n3 1\n5 1\n1 2\n') == 'Yes\n'
    assert solve('33 2\n3 13\n17 3\n2 6\n5 33\n4 18\n1 2\n31 5\n4 19\n3 16\n1 3\n9 2\n10 3\n5 1\n5 28\n21 4\n7 2\n1 4\n5 24\n30 5\n14 3\n3 11\n27 5\n8 2\n22 4\n12 3\n20 4\n26 5\n4 23\n32 5\n25 5\n15 3\n29 5\n') == 'Yes\n'
    assert solve('16 2\n1 12\n2 12\n3 12\n4 13\n5 13\n6 13\n7 16\n8 16\n9 15\n10 15\n11 15\n12 14\n13 14\n16 14\n15 14\n') == 'No\n'
    assert solve('10 980000000\n5 4\n7 1\n3 2\n10 6\n2 8\n6 4\n7 9\n1 8\n3 10\n') == 'No\n'
    assert solve('1 1\n') == 'No\n'
    assert solve('18 2\n1 4\n2 4\n3 4\n4 13\n10 5\n11 5\n12 5\n14 5\n5 13\n6 7\n8 6\n13 6\n9 6\n13 15\n15 16\n15 17\n15 18\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
