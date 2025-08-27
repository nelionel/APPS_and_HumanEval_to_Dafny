import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\nabc\nxyc\n') == 'bac'
    assert solve('1 0\nc\nb\n') == '-1\n'
    assert solve('1 1\na\na\n') == 'b'
    assert solve('2 1\naa\naa\n') == 'ab'
    assert solve('3 1\nbcb\nbca\n') == 'bcc'
    assert solve('4 3\nccbb\ncaab\n') == 'cbca'
    assert solve('4 2\nacbc\nacba\n') == 'acab'
    assert solve('4 1\nbcbc\nacab\n') == '-1\n'
    assert solve('4 2\nacbb\nbabc\n') == 'aaba'
    assert solve('5 2\nabaac\nbbbaa\n') == 'abbab'
    assert solve('5 2\nabbab\nacbab\n') == 'aabaa'
    assert solve('5 3\nbcaaa\ncbacc\n') == 'bbabb'
    assert solve('5 3\ncbacb\ncbacb\n') == 'cbbaa'
    assert solve('5 1\ncbabb\nbabaa\n') == '-1\n'
    assert solve('1 0\na\na\n') == 'a'
    assert solve('2 2\nbb\ncb\n') == 'aa'
    assert solve('2 1\ncc\nba\n') == 'ca'
    assert solve('2 0\nbb\nab\n') == '-1\n'
    assert solve('3 3\naac\nabc\n') == 'bca'
    assert solve('1 1\na\nc\n') == 'b'
    print('OK')

if __name__ == '__main__':
    main()
