import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13\n8380011223344\n') == 'YES\n'
    assert solve('15\n807345619350641\n') == 'NO\n'
    assert solve('19\n8181818181111111111\n') == 'YES\n'
    assert solve('29\n88811188118181818118111111111\n') == 'NO\n'
    assert solve('15\n980848088815548\n') == 'NO\n'
    assert solve('13\n9999999998888\n') == 'NO\n'
    assert solve('13\n0000008888888\n') == 'NO\n'
    assert solve('13\n2480011223348\n') == 'NO\n'
    assert solve('17\n87879887989788999\n') == 'YES\n'
    assert solve('21\n123456788888812378910\n') == 'NO\n'
    assert solve('15\n008880000000000\n') == 'YES\n'
    assert solve('15\n888888888888888\n') == 'YES\n'
    assert solve('15\n118388111881111\n') == 'NO\n'
    assert solve('13\n8489031863524\n') == 'YES\n'
    assert solve('17\n88818818888888888\n') == 'YES\n'
    assert solve('13\n8899989999989\n') == 'YES\n'
    assert solve('13\n1111111111188\n') == 'NO\n'
    assert solve('13\n4366464181897\n') == 'NO\n'
    assert solve('21\n888888888888888888888\n') == 'YES\n'
    assert solve('15\n778887777777777\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
