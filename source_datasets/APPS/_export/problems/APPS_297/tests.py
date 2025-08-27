import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 3\n') == 'YES\n0 0\n0 2\n4 0\n'
    assert solve('4 4 7\n') == 'NO\n'
    assert solve('3 4 2\n') == 'YES\n0 0\n0 4\n3 0\n'
    assert solve('3 4 3\n') == 'YES\n0 0\n0 4\n2 0\n'
    assert solve('3 4 12\n') == 'YES\n0 0\n0 2\n1 0\n'
    assert solve('16904235 79092881 127345237\n') == 'YES\n0 0\n0 699937\n30 0\n'
    assert solve('1000000000 999999937 1024\n') == 'YES\n0 0\n0 999999937\n1953125 0\n'
    assert solve('229999981 1000000000 2048\n') == 'NO\n'
    assert solve('1 1 2\n') == 'YES\n0 0\n0 1\n1 0\n'
    assert solve('1000000000 1000000000 2\n') == 'YES\n0 0\n0 1000000000\n1000000000 0\n'
    assert solve('799999999 217041223 5865979\n') == 'YES\n0 0\n0 74\n799999999 0\n'
    assert solve('899999963 558436066 279988\n') == 'YES\n0 0\n0 3989\n899999963 0\n'
    assert solve('217041223 799999999 5865979\n') == 'YES\n0 0\n0 799999999\n74 0\n'
    assert solve('311 2886317 897644587\n') == 'YES\n0 0\n0 1\n2 0\n'
    assert solve('1 156483121 156483121\n') == 'YES\n0 0\n0 2\n1 0\n'
    assert solve('237349317 1 237349317\n') == 'YES\n0 0\n0 1\n2 0\n'
    assert solve('1747211 283 494460713\n') == 'YES\n0 0\n0 1\n2 0\n'
    assert solve('8824 785 2\n') == 'YES\n0 0\n0 785\n8824 0\n'
    assert solve('4422 1826 3\n') == 'YES\n0 0\n0 1826\n2948 0\n'
    assert solve('4354 3801 181\n') == 'YES\n0 0\n0 42\n4354 0\n'
    print('OK')

if __name__ == '__main__':
    main()
