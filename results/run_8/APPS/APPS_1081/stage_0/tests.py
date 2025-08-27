import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == 'YES\n'
    assert solve('13\n') == 'NO\n'
    assert solve('24\n') == 'NO\n'
    assert solve('46\n') == 'YES\n'
    assert solve('1\n') == 'NO\n'
    assert solve('2\n') == 'YES\n'
    assert solve('3\n') == 'YES\n'
    assert solve('4\n') == 'YES\n'
    assert solve('10\n') == 'NO\n'
    assert solve('11\n') == 'NO\n'
    assert solve('12\n') == 'YES\n'
    assert solve('16\n') == 'NO\n'
    assert solve('20\n') == 'NO\n'
    assert solve('28\n') == 'NO\n'
    assert solve('30\n') == 'YES\n'
    assert solve('35\n') == 'YES\n'
    assert solve('37\n') == 'NO\n'
    assert solve('41\n') == 'NO\n'
    assert solve('43\n') == 'YES\n'
    assert solve('49\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
