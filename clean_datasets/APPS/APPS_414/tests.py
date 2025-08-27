import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n9 12\n2 11\n1 3\n6 10\n5 7\n4 8\n') == 'YES\n'
    assert solve('5\n1 3\n2 4\n5 9\n6 8\n7 10\n') == 'NO\n'
    assert solve('5\n5 8\n3 6\n2 9\n7 10\n1 4\n') == 'NO\n'
    assert solve('1\n1 2\n') == 'YES\n'
    assert solve('20\n20 22\n9 11\n32 36\n8 12\n14 16\n4 6\n28 30\n29 37\n15 18\n33 35\n27 31\n21 25\n2 7\n19 23\n10 39\n34 40\n5 13\n24 38\n17 26\n1 3\n') == 'YES\n'
    assert solve('20\n11 13\n21 38\n29 33\n10 18\n4 9\n2 6\n26 28\n15 39\n12 17\n8 19\n27 36\n20 22\n14 16\n3 5\n1 7\n24 37\n31 35\n30 32\n34 40\n23 25\n') == 'YES\n'
    assert solve('20\n3 13\n33 35\n6 8\n27 31\n25 28\n15 17\n11 29\n30 37\n1 5\n9 12\n20 23\n19 21\n14 18\n16 24\n7 10\n32 36\n22 26\n38 40\n34 39\n2 4\n') == 'YES\n'
    assert solve('5\n1 4\n2 5\n3 6\n7 9\n8 10\n') == 'NO\n'
    assert solve('4\n1 6\n3 5\n4 7\n2 8\n') == 'YES\n'
    assert solve('4\n1 8\n2 5\n3 6\n4 7\n') == 'NO\n'
    assert solve('6\n6 9\n4 7\n3 10\n8 11\n2 5\n1 12\n') == 'NO\n'
    assert solve('7\n9 13\n3 12\n7 11\n5 10\n6 8\n2 4\n1 14\n') == 'NO\n'
    assert solve('5\n3 6\n4 7\n5 8\n1 9\n2 10\n') == 'NO\n'
    assert solve('3\n1 4\n2 6\n3 5\n') == 'YES\n'
    assert solve('4\n3 8\n2 7\n5 6\n1 4\n') == 'NO\n'
    assert solve('5\n2 5\n1 3\n4 8\n7 9\n6 10\n') == 'YES\n'
    assert solve('5\n1 4\n2 5\n3 10\n6 8\n7 9\n') == 'NO\n'
    assert solve('5\n1 4\n3 5\n2 8\n7 9\n6 10\n') == 'YES\n'
    assert solve('5\n1 3\n2 4\n5 8\n6 9\n7 10\n') == 'NO\n'
    assert solve('4\n1 2\n3 6\n4 7\n5 8\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
