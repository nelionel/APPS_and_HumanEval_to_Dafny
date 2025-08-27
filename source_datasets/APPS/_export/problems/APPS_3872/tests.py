import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aaba\nabaa\n') == 'YES\n'
    assert solve('aabb\nabab\n') == 'NO\n'
    assert solve('a\na\n') == 'YES\n'
    assert solve('a\nb\n') == 'NO\n'
    assert solve('ab\nab\n') == 'YES\n'
    assert solve('ab\nba\n') == 'YES\n'
    assert solve('ab\nbb\n') == 'NO\n'
    assert solve('zzaa\naazz\n') == 'YES\n'
    assert solve('azza\nzaaz\n') == 'YES\n'
    assert solve('abc\nabc\n') == 'YES\n'
    assert solve('abc\nacb\n') == 'NO\n'
    assert solve('azzz\nzzaz\n') == 'YES\n'
    assert solve('abcd\ndcab\n') == 'YES\n'
    assert solve('abcd\ncdab\n') == 'YES\n'
    assert solve('abcd\ndcba\n') == 'YES\n'
    assert solve('abcd\nacbd\n') == 'NO\n'
    assert solve('oloaxgddgujq\noloaxgujqddg\n') == 'YES\n'
    assert solve('uwzwdxfmosmqatyv\ndxfmzwwusomqvyta\n') == 'YES\n'
    assert solve('hagnzomowtledfdotnll\nledfdotnllomowthagnz\n') == 'YES\n'
    assert solve('snyaydaeobufdg\nsnyaydaeobufdg\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
