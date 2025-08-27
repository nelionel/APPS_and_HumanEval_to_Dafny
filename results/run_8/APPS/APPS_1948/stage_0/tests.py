import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2\n2 3\n2 4\n') == '4\n'
    assert solve('5 2\n1 2\n2 3\n3 4\n2 5\n') == '6\n'
    assert solve('2 2\n2 1\n') == '2\n'
    assert solve('3 3\n2 1\n3 1\n') == '2\n'
    assert solve('3 3\n1 2\n3 2\n') == '4\n'
    assert solve('10 4\n5 4\n8 3\n4 6\n5 3\n7 9\n1 3\n5 10\n2 9\n9 8\n') == '8\n'
    assert solve('10 7\n8 7\n2 8\n2 3\n10 6\n4 6\n4 1\n10 5\n7 5\n9 8\n') == '16\n'
    assert solve('8 3\n2 1\n3 1\n4 3\n5 1\n6 1\n7 1\n8 6\n') == '4\n'
    assert solve('34 33\n2 1\n3 2\n4 3\n5 2\n6 3\n7 2\n8 5\n9 7\n10 8\n11 7\n12 7\n13 8\n14 2\n15 10\n16 1\n17 9\n18 14\n19 1\n20 2\n21 8\n22 21\n23 9\n24 6\n25 2\n26 20\n27 5\n28 20\n29 2\n30 10\n31 14\n32 12\n33 15\n34 8\n') == '12\n'
    print('OK')

if __name__ == '__main__':
    main()
