import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('26 6\n') == 'YES\n1 2 4 5 6 8 \n'
    assert solve('8 3\n') == 'NO\n'
    assert solve('1 1\n') == 'YES\n1 \n'
    assert solve('9 4\n') == 'NO\n'
    assert solve('7 2\n') == 'YES\n3 4 \n'
    assert solve('1000000000 100000\n') == 'NO\n'
    assert solve('999961559 44720\n') == 'NO\n'
    assert solve('800019998 40000\n') == 'NO\n'
    assert solve('813491792 78123\n') == 'NO\n'
    assert solve('4 2\n') == 'NO\n'
    assert solve('1 2\n') == 'NO\n'
    assert solve('1 3\n') == 'NO\n'
    assert solve('1 4\n') == 'NO\n'
    assert solve('2 1\n') == 'YES\n2 \n'
    assert solve('2 2\n') == 'NO\n'
    assert solve('2 3\n') == 'NO\n'
    assert solve('2 4\n') == 'NO\n'
    assert solve('3 1\n') == 'YES\n3 \n'
    assert solve('3 2\n') == 'YES\n1 2 \n'
    assert solve('3 3\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
