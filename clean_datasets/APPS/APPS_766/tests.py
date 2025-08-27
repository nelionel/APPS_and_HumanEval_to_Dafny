import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ababa\n') == 'Yes\n'
    assert solve('zzcxx\n') == 'Yes\n'
    assert solve('yeee\n') == 'No\n'
    assert solve('a\n') == 'No\n'
    assert solve('bbab\n') == 'No\n'
    assert solve('abcd\n') == 'Yes\n'
    assert solve('abc\n') == 'No\n'
    assert solve('abcdaaaa\n') == 'Yes\n'
    assert solve('aaaaaaaaaaaaaaa\n') == 'No\n'
    assert solve('adb\n') == 'No\n'
    assert solve('dcccbad\n') == 'Yes\n'
    assert solve('bcbccccccca\n') == 'Yes\n'
    assert solve('abcdefgh\n') == 'No\n'
    assert solve('aabcdef\n') == 'No\n'
    assert solve('aabc\n') == 'Yes\n'
    assert solve('ssab\n') == 'Yes\n'
    assert solve('ccdd\n') == 'Yes\n'
    assert solve('abcc\n') == 'Yes\n'
    assert solve('ab\n') == 'No\n'
    assert solve('abcde\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
