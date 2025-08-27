import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 3 0\n') == '5'
    assert solve('6 3\n1 4 4 7 3 4\n') == '19'
    assert solve('1 1\n1\n') == '1'
    assert solve('20 30\n12966621 605258806 109693421 1054599936 474064603 791793239 844397683 0 461905632 520812549 153707881 1073741823 447929235 744767749 929174361 221978300 472269622 786604661 1045132848 886945182\n') == '207'
    assert solve('20 30\n30095551 1073741823 319405832 582219539 834291739 1073741823 834291739 491522284 582219539 812740772 261001051 553222931 796331080 759003208 759003208 0 1043646272 1073741823 834291739 1073741823\n') == '193'
    assert solve('1 1\n0\n') == '1'
    assert solve('1 2\n3\n') == '1'
    assert solve('1 30\n405246759\n') == '1'
    assert solve('1 25\n0\n') == '1'
    assert solve('1 29\n266408128\n') == '1'
    assert solve('2 1\n0 0\n') == '2'
    assert solve('2 1\n1 0\n') == '2'
    assert solve('2 1\n1 1\n') == '2'
    assert solve('2 30\n566968935 0\n') == '3'
    assert solve('2 30\n1073741823 1073741823\n') == '2'
    assert solve('2 22\n0 0\n') == '2'
    assert solve('3 30\n1073741823 1073741823 599434043\n') == '5'
    assert solve('3 26\n67108863 0 0\n') == '4'
    assert solve('3 29\n509589897 536870911 536870911\n') == '5'
    assert solve('3 30\n1073741823 192052468 987641003\n') == '6'
    print('OK')

if __name__ == '__main__':
    main()
