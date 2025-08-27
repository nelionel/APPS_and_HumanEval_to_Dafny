import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 3\n') == '0 2\n'
    assert solve('500000000000 500000000000 1000000000000\n') == '0 0\n'
    assert solve('500000000000 500000000001 1000000000000\n') == '0 1\n'
    assert solve('500000000000 499999999999 1000000000000\n') == '0 0\n'
    assert solve('0 0 0\n') == '0 0\n'
    assert solve('0 0 1000000000000\n') == '0 0\n'
    assert solve('0 1000000000000 0\n') == '0 1000000000000\n'
    assert solve('0 1000000000000 1000000000000\n') == '0 0\n'
    assert solve('1000000000000 0 0\n') == '1000000000000 0\n'
    assert solve('1000000000000 0 1000000000000\n') == '0 0\n'
    assert solve('1000000000000 1000000000000 0\n') == '1000000000000 1000000000000\n'
    assert solve('1000000000000 1000000000000 1000000000000\n') == '0 1000000000000\n'
    assert solve('999664720736 99150401673 9177110689\n') == '990487610047 99150401673\n'
    assert solve('999553244087 9473760141 99451169880\n') == '900102074207 9473760141\n'
    assert solve('99818575601 999284522381 9657141929\n') == '90161433672 999284522381\n'
    assert solve('99374288514 9551434405 999519154734\n') == '0 0\n'
    assert solve('9352360840 999532174388 99550343731\n') == '0 909334191497\n'
    assert solve('9839285289 99663130322 999454076321\n') == '0 0\n'
    print('OK')

if __name__ == '__main__':
    main()
