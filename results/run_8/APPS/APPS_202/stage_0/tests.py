import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0\n4 5\n') == '5\n'
    assert solve('3 4\n6 1\n') == '3\n'
    assert solve('0 0\n4 6\n') == '6\n'
    assert solve('1 1\n-3 -5\n') == '6\n'
    assert solve('-1 -1\n-10 100\n') == '101\n'
    assert solve('1 -1\n100 -100\n') == '99\n'
    assert solve('-1000000000 -1000000000\n1000000000 1000000000\n') == '2000000000\n'
    assert solve('-1000000000 -1000000000\n0 999999999\n') == '1999999999\n'
    assert solve('0 0\n2 1\n') == '2\n'
    assert solve('10 0\n100 0\n') == '90\n'
    assert solve('1 5\n6 4\n') == '5\n'
    assert solve('0 0\n5 4\n') == '5\n'
    assert solve('10 1\n20 1\n') == '10\n'
    assert solve('1 1\n-3 4\n') == '4\n'
    assert solve('-863407280 504312726\n786535210 -661703810\n') == '1649942490\n'
    assert solve('-588306085 -741137832\n341385643 152943311\n') == '929691728\n'
    assert solve('0 0\n4 0\n') == '4\n'
    assert solve('93097194 -48405232\n-716984003 -428596062\n') == '810081197\n'
    assert solve('9 1\n1 1\n') == '8\n'
    assert solve('4 6\n0 4\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
