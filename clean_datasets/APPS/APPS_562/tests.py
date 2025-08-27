import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2\n2 3\n4 5\n') == 'YES\n'
    assert solve('4\n1 2\n2 3\n2 3\n1 2\n') == 'NO\n'
    assert solve('4\n0 1\n1 2\n2 3\n3 4\n') == 'YES\n'
    assert solve('3\n1 2\n2 3\n2 4\n') == 'NO\n'
    assert solve('3\n0 100\n0 100\n0 100\n') == 'NO\n'
    assert solve('1\n0 1000000000\n') == 'YES\n'
    assert solve('2\n0 1\n0 1\n') == 'YES\n'
    assert solve('3\n2 3\n4 5\n1 6\n') == 'YES\n'
    assert solve('5\n1 3\n1 4\n4 10\n5 8\n9 11\n') == 'YES\n'
    assert solve('3\n1 2\n1 2\n2 3\n') == 'NO\n'
    assert solve('4\n1 100\n10 15\n20 25\n30 35\n') == 'YES\n'
    assert solve('3\n1 8\n6 7\n8 11\n') == 'YES\n'
    assert solve('5\n1 2\n3 5\n4 7\n8 9\n5 10\n') == 'NO\n'
    assert solve('4\n1 7\n2 3\n4 5\n6 7\n') == 'YES\n'
    assert solve('4\n1 100\n50 51\n60 90\n51 52\n') == 'NO\n'
    assert solve('3\n1 10\n2 9\n3 8\n') == 'NO\n'
    assert solve('2\n0 4\n0 4\n') == 'YES\n'
    assert solve('2\n0 2\n0 6\n') == 'YES\n'
    assert solve('5\n3 4\n21 26\n12 17\n9 14\n15 16\n') == 'YES\n'
    assert solve('5\n1 4\n13 15\n11 12\n9 15\n2 5\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
