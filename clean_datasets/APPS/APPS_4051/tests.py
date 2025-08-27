import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == 'YES\n'
    assert solve('3\n3 1 2\n') == 'NO\n'
    assert solve('1\n13\n') == 'YES\n'
    assert solve('10\n67 67 67 67 67 67 67 67 67 67\n') == 'YES\n'
    assert solve('10\n16 17 16 15 14 15 16 17 16 15\n') == 'YES\n'
    assert solve('4\n54 54 54 55\n') == 'YES\n'
    assert solve('3\n68 67 67\n') == 'YES\n'
    assert solve('5\n46 46 47 46 45\n') == 'YES\n'
    assert solve('4\n14 15 15 16\n') == 'YES\n'
    assert solve('6\n59 59 60 60 59 58\n') == 'YES\n'
    assert solve('3\n40 40 40\n') == 'YES\n'
    assert solve('4\n90 91 90 91\n') == 'YES\n'
    assert solve('10\n9 9 9 10 10 9 8 8 9 9\n') == 'YES\n'
    assert solve('3\n22 23 24\n') == 'YES\n'
    assert solve('9\n71 71 70 70 71 70 69 70 71\n') == 'YES\n'
    assert solve('9\n15 14 14 13 13 12 13 13 14\n') == 'YES\n'
    assert solve('4\n61 60 60 60\n') == 'YES\n'
    assert solve('4\n16 17 17 18\n') == 'YES\n'
    assert solve('6\n87 86 86 86 85 86\n') == 'YES\n'
    assert solve('5\n64 63 63 62 61\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
