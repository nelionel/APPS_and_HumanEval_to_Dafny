import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 7\n') == 'YES\n'
    assert solve('100 99\n') == 'YES\n'
    assert solve('100 50\n') == 'NO\n'
    assert solve('1000000000 1\n') == 'YES\n'
    assert solve('100 10002\n') == 'NO\n'
    assert solve('4 7\n') == 'NO\n'
    assert solve('4 11\n') == 'YES\n'
    assert solve('5 781\n') == 'YES\n'
    assert solve('7 9\n') == 'NO\n'
    assert solve('5077 5988\n') == 'NO\n'
    assert solve('2 9596\n') == 'YES\n'
    assert solve('4 1069\n') == 'YES\n'
    assert solve('4 7134\n') == 'NO\n'
    assert solve('4 9083\n') == 'NO\n'
    assert solve('4 7927\n') == 'NO\n'
    assert solve('4 6772\n') == 'NO\n'
    assert solve('5 782\n') == 'NO\n'
    assert solve('4 1000000000\n') == 'NO\n'
    assert solve('4 357913941\n') == 'YES\n'
    assert solve('4 357918037\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
