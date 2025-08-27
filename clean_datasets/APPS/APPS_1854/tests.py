import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 2 2\n') == 'YES 2\n2\n1 2\n2 3\n'
    assert solve('5\n1 4 1 1 1\n') == 'YES 2\n4\n5 2\n2 4\n2 3\n2 1\n'
    assert solve('3\n1 1 1\n') == 'NO\n'
    assert solve('3\n1 1 2\n') == 'YES 2\n2\n2 3\n3 1\n'
    assert solve('4\n2 1 2 1\n') == 'YES 3\n3\n4 1\n1 3\n3 2\n'
    assert solve('5\n1 2 1 1 2\n') == 'NO\n'
    assert solve('5\n1 1 1 3 1\n') == 'NO\n'
    assert solve('100\n1 5 1 1 1 2 3 2 1 4 2 2 1 2 1 2 2 2 2 1 1 2 2 2 2 2 2 1 2 2 2 1 1 1 2 2 1 1 2 3 2 2 3 1 2 4 2 1 2 1 2 4 2 1 2 3 1 3 1 2 2 1 2 2 3 1 1 1 5 2 2 2 3 3 1 3 1 2 2 4 1 2 1 3 1 5 3 3 1 1 2 1 3 2 1 2 2 2 3 2\n') == 'NO\n'
    assert solve('17\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 2\n') == 'YES 16\n16\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n10 11\n11 12\n12 13\n13 14\n14 15\n15 16\n16 17\n'
    assert solve('3\n1 2 2\n') == 'YES 2\n2\n1 2\n2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
