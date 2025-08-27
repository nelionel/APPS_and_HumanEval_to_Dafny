import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n'
    assert solve('4\n') == '2\n'
    assert solve('3\n') == '1\n'
    assert solve('8\n') == '3\n'
    assert solve('10\n') == '4\n'
    assert solve('100000000000000000\n') == '33333333333333334\n'
    assert solve('99999999999999999\n') == '3703703703703704\n'
    assert solve('50031545098999707\n') == '1\n'
    assert solve('16677181699666569\n') == '1\n'
    assert solve('72900000000000\n') == '33333333334\n'
    assert solve('99999999999999997\n') == '33333333333333333\n'
    assert solve('58061299250691018\n') == '32\n'
    assert solve('49664023559436051\n') == '128191526\n'
    assert solve('66708726798666276\n') == '2\n'
    assert solve('29442431889534807\n') == '48\n'
    assert solve('70414767176369958\n') == '13\n'
    assert solve('93886356235159944\n') == '51\n'
    assert solve('97626528902553453\n') == '551104613133\n'
    assert solve('52013157885656046\n') == '880847395988\n'
    assert solve('37586570003500923\n') == '548\n'
    print('OK')

if __name__ == '__main__':
    main()
