import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6 3\n1 1 2 3\n2 6 1 2\n2 6 2 4\n') == 'YES\nNO\nYES\n'
    assert solve('2 3 5\n2 3 1 2\n2 3 2 3\n1 1 1 1\n1 2 1 2\n2 1 2 1\n') == 'YES\nYES\nYES\nYES\nYES\n'
    assert solve('1 1 10\n1 1 1 1\n1 1 1 1\n1 1 2 1\n1 1 1 1\n2 1 2 1\n2 1 1 1\n1 1 2 1\n1 1 2 1\n2 1 1 1\n2 1 1 1\n') == 'YES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\n'
    assert solve('999999937 999999929 1\n2 501178581 1 294328591\n') == 'YES\n'
    assert solve('999999929 999999937 1\n2 271242041 1 483802068\n') == 'YES\n'
    assert solve('15 10 1\n1 7 2 5\n') == 'YES\n'
    assert solve('7 7 1\n1 1 2 2\n') == 'NO\n'
    assert solve('3 9 1\n1 1 2 4\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
