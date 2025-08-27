import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 2 5 3 4 6\n01110\n') == 'YES\n'
    assert solve('6\n1 2 5 3 4 6\n01010\n') == 'NO\n'
    assert solve('6\n1 6 3 4 5 2\n01101\n') == 'NO\n'
    assert solve('6\n2 3 1 4 5 6\n01111\n') == 'NO\n'
    assert solve('4\n2 3 1 4\n011\n') == 'NO\n'
    assert solve('2\n2 1\n0\n') == 'NO\n'
    assert solve('5\n1 2 4 5 3\n0101\n') == 'NO\n'
    assert solve('5\n1 2 4 5 3\n0001\n') == 'NO\n'
    assert solve('5\n1 4 5 2 3\n0110\n') == 'NO\n'
    assert solve('5\n4 5 1 2 3\n0111\n') == 'NO\n'
    assert solve('3\n3 1 2\n10\n') == 'NO\n'
    assert solve('5\n2 3 4 5 1\n0011\n') == 'NO\n'
    assert solve('16\n3 4 14 16 11 7 13 9 10 8 6 5 15 12 1 2\n111111101111111\n') == 'NO\n'
    assert solve('5\n1 5 3 4 2\n1101\n') == 'NO\n'
    assert solve('6\n6 1 2 3 4 5\n11101\n') == 'NO\n'
    assert solve('3\n2 3 1\n01\n') == 'NO\n'
    assert solve('6\n1 6 3 4 5 2\n01110\n') == 'NO\n'
    assert solve('7\n1 7 3 4 5 6 2\n010001\n') == 'NO\n'
    assert solve('5\n5 2 3 4 1\n1001\n') == 'NO\n'
    assert solve('4\n1 3 4 2\n001\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
