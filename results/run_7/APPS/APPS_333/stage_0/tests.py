import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abcd\ndefgh\n') == '5\n'
    assert solve('a\na\n') == '-1\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaacccccccccccccccccccccccccccccccccccccccccccccccccc\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaadddddddddddddddddddddddddddddddddddddddddddddddddd\n') == '100\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == '199\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\nbbbbbbbbbbbbbbbbbbb\n') == '99\n'
    assert solve('abcde\nfghij\n') == '5\n'
    assert solve('abcde\nabcdf\n') == '5\n'
    assert solve('abcde\nbbcde\n') == '5\n'
    assert solve('abcde\neabcd\n') == '5\n'
    assert solve('abcdefgh\nabdcefgh\n') == '8\n'
    assert solve('mmmmm\nmnmmm\n') == '5\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\naaaaaaaaaaaaaaaaaabaaaaaaaaaaaaaaa\n') == '34\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\nzabcdefghijklmnopqrstuvwxy\n') == '26\n'
    assert solve('a\nab\n') == '2\n'
    assert solve('b\nab\n') == '2\n'
    assert solve('ab\nb\n') == '2\n'
    assert solve('ab\nc\n') == '2\n'
    assert solve('aaaaaa\naaaaaa\n') == '-1\n'
    assert solve('abacaba\nabacaba\n') == '-1\n'
    assert solve('aabb\nbbaa\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
