import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('banana\n4\n') == '2\nbaan\n'
    assert solve('banana\n3\n') == '3\nnab\n'
    assert solve('banana\n2\n') == '-1\n'
    assert solve('b\n1\n') == '1\nb\n'
    assert solve('aba\n2\n') == '2\nab\n'
    assert solve('aaa\n2\n') == '2\naa\n'
    assert solve('aa\n3\n') == '1\naaa\n'
    assert solve('aaaaaaaabbbbbccccccccccccccccccccccccccccccc\n7\n') == '8\nabcccca\n'
    assert solve('aaaaa\n10\n') == '1\naaaaaaaaaa\n'
    assert solve('baba\n3\n') == '2\naba\n'
    assert solve('aan\n5\n') == '1\naanaa\n'
    assert solve('banana\n5\n') == '2\naabna\n'
    assert solve('a\n5\n') == '1\naaaaa\n'
    assert solve('aaaaaaa\n5\n') == '2\naaaaa\n'
    assert solve('abc\n100\n') == '1\nabcaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('zzz\n4\n') == '1\nzzza\n'
    assert solve('aaabbb\n3\n') == '3\naba\n'
    assert solve('abc\n5\n') == '1\nabcaa\n'
    assert solve('abc\n10\n') == '1\nabcaaaaaaa\n'
    assert solve('aaaaa\n100\n') == '1\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    print('OK')

if __name__ == '__main__':
    main()
