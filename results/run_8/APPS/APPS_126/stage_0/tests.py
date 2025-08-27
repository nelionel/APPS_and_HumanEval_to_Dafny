import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n586\n') == 'NO\n'
    assert solve('2\n09\n') == 'NO\n'
    assert solve('9\n123456789\n') == 'YES\n'
    assert solve('3\n911\n') == 'YES\n'
    assert solve('3\n089\n') == 'NO\n'
    assert solve('3\n159\n') == 'YES\n'
    assert solve('9\n000000000\n') == 'NO\n'
    assert solve('4\n0874\n') == 'NO\n'
    assert solve('6\n235689\n') == 'NO\n'
    assert solve('2\n10\n') == 'YES\n'
    assert solve('3\n358\n') == 'NO\n'
    assert solve('6\n123456\n') == 'NO\n'
    assert solve('1\n0\n') == 'NO\n'
    assert solve('4\n0068\n') == 'NO\n'
    assert solve('6\n021149\n') == 'YES\n'
    assert solve('5\n04918\n') == 'YES\n'
    assert solve('2\n05\n') == 'NO\n'
    assert solve('4\n0585\n') == 'NO\n'
    assert solve('4\n0755\n') == 'NO\n'
    assert solve('2\n08\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
