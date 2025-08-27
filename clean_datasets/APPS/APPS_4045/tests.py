import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\nab\nbc\n') == 'YES\nacbacb\n'
    assert solve('3\naa\nbc\n') == 'YES\nacbacbacb\n'
    assert solve('1\ncb\nac\n') == 'YES\nabc\n'
    assert solve('1\nab\ncb\n') == 'YES\nbac\n'
    assert solve('3\nbb\ncb\n') == 'YES\nabcabcabc\n'
    assert solve('4\naa\nbb\n') == 'YES\nabcabcabcabc\n'
    assert solve('4\naa\nbc\n') == 'YES\nacbacbacbacb\n'
    assert solve('4\nbc\nca\n') == 'YES\nacbacbacbacb\n'
    assert solve('10\naa\naa\n') == 'YES\nabcabcabcabcabcabcabcabcabcabc\n'
    assert solve('10\nac\nab\n') == 'YES\nbbbbbbbbbbccccccccccaaaaaaaaaa\n'
    assert solve('10\nbb\nbc\n') == 'YES\nacbacbacbacbacbacbacbacbacbacb\n'
    assert solve('20\nca\nab\n') == 'YES\nacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacb\n'
    assert solve('20\ncc\nac\n') == 'YES\nabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc\n'
    assert solve('20\nab\nbb\n') == 'YES\nacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacb\n'
    assert solve('100\nab\nac\n') == 'YES\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('100\naa\nba\n') == 'YES\nabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc\n'
    assert solve('100\nbc\nbb\n') == 'YES\nacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacbacb\n'
    assert solve('1\nca\nba\n') == 'YES\nabc\n'
    assert solve('2\nbc\nca\n') == 'YES\nacbacb\n'
    assert solve('1\nab\nbb\n') == 'YES\nacb\n'
    print('OK')

if __name__ == '__main__':
    main()
