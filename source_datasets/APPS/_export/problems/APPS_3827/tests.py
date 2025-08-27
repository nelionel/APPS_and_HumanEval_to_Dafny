import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aaabccc\n') == 'YES\n'
    assert solve('bbacc\n') == 'NO\n'
    assert solve('aabc\n') == 'YES\n'
    assert solve('aabbcc\n') == 'YES\n'
    assert solve('aaacccbb\n') == 'NO\n'
    assert solve('abc\n') == 'YES\n'
    assert solve('acba\n') == 'NO\n'
    assert solve('bbabbc\n') == 'NO\n'
    assert solve('bbbabacca\n') == 'NO\n'
    assert solve('aabcbcaca\n') == 'NO\n'
    assert solve('aaaaabbbbbb\n') == 'NO\n'
    assert solve('c\n') == 'NO\n'
    assert solve('cc\n') == 'NO\n'
    assert solve('bbb\n') == 'NO\n'
    assert solve('bc\n') == 'NO\n'
    assert solve('ccbcc\n') == 'NO\n'
    assert solve('aaa\n') == 'NO\n'
    assert solve('aaccaa\n') == 'NO\n'
    assert solve('a\n') == 'NO\n'
    assert solve('b\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
