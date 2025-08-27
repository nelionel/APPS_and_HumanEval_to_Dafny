import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\naaa\n') == 'aa\n'
    assert solve('5\nabcda\n') == 'abca\n'
    assert solve('2\nzz\n') == 'z\n'
    assert solve('2\nok\n') == 'k\n'
    assert solve('4\nabcd\n') == 'abc\n'
    assert solve('5\naabbb\n') == 'aabb\n'
    assert solve('2\nas\n') == 'a\n'
    assert solve('7\nabcdeef\n') == 'abcdee\n'
    assert solve('2\nab\n') == 'a\n'
    assert solve('3\nabc\n') == 'ab\n'
    assert solve('26\nlolthisiscoolfreehackforya\n') == 'llthisiscoolfreehackforya\n'
    assert solve('5\nabcde\n') == 'abcd\n'
    assert solve('5\nbbbbd\n') == 'bbbb\n'
    assert solve('6\nabcdef\n') == 'abcde\n'
    assert solve('5\naaccd\n') == 'aacc\n'
    assert solve('2\nae\n') == 'a\n'
    assert solve('2\ncq\n') == 'c\n'
    assert solve('5\nabccc\n') == 'abcc\n'
    assert solve('6\naaaabb\n') == 'aaaab\n'
    assert solve('3\nabb\n') == 'ab\n'
    print('OK')

if __name__ == '__main__':
    main()
