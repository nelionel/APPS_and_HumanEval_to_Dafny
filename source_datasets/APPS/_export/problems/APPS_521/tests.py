import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nCY??Y\n') == 'Yes\n'
    assert solve('5\nC?C?Y\n') == 'Yes\n'
    assert solve('5\n?CYC?\n') == 'Yes\n'
    assert solve('5\nC??MM\n') == 'No\n'
    assert solve('3\nMMY\n') == 'No\n'
    assert solve('15\n??YYYYYY??YYYY?\n') == 'No\n'
    assert solve('100\nYCY?CMCMCYMYMYC?YMYMYMY?CMC?MCMYCMYMYCM?CMCM?CMYMYCYCMCMCMCMCMYM?CYCYCMCM?CY?MYCYCMYM?CYCYCYMY?CYCYC\n') == 'No\n'
    assert solve('1\nC\n') == 'No\n'
    assert solve('1\n?\n') == 'Yes\n'
    assert solve('2\nMY\n') == 'No\n'
    assert solve('2\n?M\n') == 'Yes\n'
    assert solve('2\nY?\n') == 'Yes\n'
    assert solve('2\n??\n') == 'Yes\n'
    assert solve('3\n??C\n') == 'Yes\n'
    assert solve('3\nM??\n') == 'Yes\n'
    assert solve('3\nYCM\n') == 'No\n'
    assert solve('3\n?C?\n') == 'Yes\n'
    assert solve('3\nMC?\n') == 'Yes\n'
    assert solve('4\nCYCM\n') == 'No\n'
    assert solve('4\nM?CM\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
