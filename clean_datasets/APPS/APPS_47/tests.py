import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 -2\n-3 8 -2 1 -6\n') == '22\n'
    assert solve('12 -3\n1 3 3 7 1 3 3 7 1 3 3 7\n') == '42\n'
    assert solve('5 10\n-1 -2 -3 -4 -5\n') == '0\n'
    assert solve('10 100\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '1000000000000\n'
    assert solve('3 0\n1 -10 2\n') == '3\n'
    assert solve('5 0\n5 -10 -10 -10 6\n') == '11\n'
    assert solve('5 0\n-12 10 -9 10 -12\n') == '20\n'
    assert solve('5 0\n-3 8 -2 1 -6\n') == '9\n'
    assert solve('5 -2\n-5 5 -5 5 5\n') == '25\n'
    assert solve('5 0\n10 -5 10 -4 7\n') == '23\n'
    assert solve('5 0\n100 -2 -3 -4 5\n') == '105\n'
    assert solve('5 -1\n-3 3 -5 0 -5\n') == '13\n'
    assert solve('8 -5\n-1 1 -4 0 1 -5 2 0\n') == '43\n'
    assert solve('6 -1\n-1 1 -1 1 -1 1\n') == '3\n'
    assert solve('7 0\n5 -5 -5 -5 5 5 5\n') == '20\n'
    assert solve('5 0\n1 -1 -2 3 -4\n') == '4\n'
    assert solve('5 0\n1 -10 2 -10 3\n') == '5\n'
    assert solve('12 0\n516886745 863558529 725534320 -476894082 -367873680 984444967 -179610789 -226927004 -433201102 -328480313 836969657 -860311698\n') == '3090424561\n'
    assert solve('8 0\n-2 -3 4 -1 -2 1 5 -3\n') == '10\n'
    assert solve('5 0\n0 -2 1 -4 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
