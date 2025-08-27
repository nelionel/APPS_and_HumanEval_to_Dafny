import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 5\n') == 'YES\n1 2 131072 131078 0 \n'
    assert solve('3 6\n') == 'YES\n131072 131078 0 \n'
    assert solve('3 0\n') == 'YES\n393216 131072 262144\n'
    assert solve('1 0\n') == 'YES\n0\n'
    assert solve('3 3\n') == 'YES\n131072 131075 0 \n'
    assert solve('32 32\n') == 'YES\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 131072 131105 0 \n'
    assert solve('32 31\n') == 'YES\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 131072 131102 0 \n'
    assert solve('1 1\n') == 'YES\n1\n'
    assert solve('2 0\n') == 'NO\n'
    assert solve('3 1\n') == 'YES\n131072 131073 0 \n'
    assert solve('3 2\n') == 'YES\n131072 131074 0 \n'
    assert solve('3 5\n') == 'YES\n131072 131077 0 \n'
    assert solve('3 4\n') == 'YES\n131072 131076 0 \n'
    assert solve('3 10203\n') == 'YES\n131072 141275 0 \n'
    assert solve('3 10100\n') == 'YES\n131072 141172 0 \n'
    assert solve('5 0\n') == 'YES\n1 2 131072 131075 0 \n'
    assert solve('5 1\n') == 'YES\n1 2 131072 131074 0 \n'
    assert solve('5 2\n') == 'YES\n1 2 131072 131073 0 \n'
    assert solve('5 3\n') == 'YES\n1 2 393216 131072 262144\n'
    assert solve('5 4\n') == 'YES\n1 2 131072 131079 0 \n'
    print('OK')

if __name__ == '__main__':
    main()
