import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 1 0 1 1 0\n3\nXL\nS,M\nXL,XXL\n') == 'YES\nXL\nM\nXXL\n'
    assert solve('1 1 2 0 1 1\n5\nS\nM\nS,M\nXXL,XXXL\nXL,XXL\n') == 'NO\n'
    assert solve('1 2 4 4 1 1\n10\nXL\nXL\nS,M\nL\nM,L\nL\nS,M\nM\nXL,XXL\nXL\n') == 'YES\nXL\nXL\nS\nL\nL\nL\nM\nM\nXL\nXL\n'
    assert solve('1 3 0 2 2 2\n10\nL,XL\nS,M\nXXL,XXXL\nS,M\nS,M\nXXXL\nXL,XXL\nXXL\nS,M\nXL\n') == 'YES\nXL\nS\nXXXL\nM\nM\nXXXL\nXXL\nXXL\nM\nXL\n'
    assert solve('5 1 5 2 4 3\n20\nL,XL\nS,M\nL,XL\nXXL,XXXL\nS,M\nS,M\nXL,XXL\nL,XL\nS,M\nL,XL\nS,M\nM,L\nXXL,XXXL\nXXL,XXXL\nL\nXXL,XXXL\nXL,XXL\nM,L\nS,M\nXXL\n') == 'YES\nL\nS\nL\nXXL\nS\nS\nXXL\nXL\nS\nXL\nS\nL\nXXXL\nXXXL\nL\nXXXL\nXXL\nL\nM\nXXL\n'
    assert solve('4 8 8 1 6 3\n30\nS,M\nM,L\nM\nXXL,XXXL\nXXL\nM,L\nS,M\nS,M\nXXL,XXXL\nL\nL\nS,M\nM\nL,XL\nS,M\nM,L\nL\nXXL,XXXL\nS,M\nXXL\nM,L\nM,L\nM,L\nXXL\nXXL,XXXL\nM,L\nS,M\nXXL\nM,L\nXXL,XXXL\n') == 'YES\nS\nM\nM\nXXL\nXXL\nM\nS\nS\nXXL\nL\nL\nS\nM\nXL\nM\nM\nL\nXXXL\nM\nXXL\nL\nL\nL\nXXL\nXXXL\nL\nM\nXXL\nL\nXXXL\n'
    assert solve('1 0 0 0 0 0\n1\nS\n') == 'YES\nS\n'
    assert solve('0 1 0 0 0 0\n1\nS\n') == 'NO\n'
    assert solve('1 0 0 0 0 0\n1\nM\n') == 'NO\n'
    assert solve('0 1 0 0 0 0\n1\nM\n') == 'YES\nM\n'
    assert solve('0 0 0 0 0 1\n1\nL\n') == 'NO\n'
    assert solve('0 0 1 0 0 0\n1\nL\n') == 'YES\nL\n'
    assert solve('0 0 0 1 0 0\n1\nXL\n') == 'YES\nXL\n'
    assert solve('1 0 0 0 0 0\n1\nXL\n') == 'NO\n'
    assert solve('0 0 0 0 1 0\n1\nXXL\n') == 'YES\nXXL\n'
    assert solve('0 1 0 0 0 0\n1\nXXL\n') == 'NO\n'
    assert solve('0 0 0 0 0 1\n1\nXXXL\n') == 'YES\nXXXL\n'
    assert solve('0 0 1 0 0 0\n1\nXXXL\n') == 'NO\n'
    assert solve('1 2 3 6 1 2\n10\nXL\nXL\nM\nL,XL\nL,XL\nL,XL\nS\nS,M\nXL\nL,XL\n') == 'YES\nXL\nXL\nM\nL\nL\nL\nS\nM\nXL\nXL\n'
    assert solve('9 8 1 7 2 3\n20\nL,XL\nM,L\nS\nXL,XXL\nM,L\nXL,XXL\nS\nL,XL\nS,M\nS,M\nXXL,XXXL\nS,M\nS,M\nS,M\nXL,XXL\nL\nXXL,XXXL\nS,M\nXL,XXL\nM,L\n') == 'YES\nXL\nM\nS\nXL\nM\nXL\nS\nXL\nS\nS\nXXL\nS\nS\nS\nXL\nL\nXXL\nS\nXL\nM\n'
    print('OK')

if __name__ == '__main__':
    main()
