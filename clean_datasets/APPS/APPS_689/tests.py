import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2\ncaa\ncbb\n3\ncba\ncba\ncbb\n4\nccab\ncbac\nbca\nacbcc\n4\nacb\ncaf\nc\ncbafc\n') == 'YES\nNO\nYES\nNO\n'
    assert solve('1\n3\ncca\ncca\ncaa\n') == 'NO\n'
    assert solve('1\n3\nabca\nabc\nbca\n') == 'NO\n'
    assert solve('1\n2\naab\nabb\n') == 'NO\n'
    assert solve('1\n3\ncaac\ncbbb\naaac\n') == 'NO\n'
    assert solve('1\n2\naaaaaaa\naaaaaa\n') == 'NO\n'
    assert solve('1\n2\nxx\nz\n') == 'NO\n'
    assert solve('1\n3\nabc\nabc\nabcdddd\n') == 'NO\n'
    assert solve('1\n2\naa\nbbb\n') == 'NO\n'
    assert solve('1\n3\na\naa\naaaa\n') == 'NO\n'
    assert solve('1\n2\nabc\nadc\n') == 'NO\n'
    assert solve('1\n2\nzzz\nzzzz\n') == 'NO\n'
    assert solve('1\n2\naa\nb\n') == 'NO\n'
    assert solve('1\n2\naa\naaa\n') == 'NO\n'
    assert solve('1\n2\nz\ny\n') == 'NO\n'
    assert solve('1\n3\naaa\nabb\nabb\n') == 'NO\n'
    assert solve('1\n3\nadddd\na\na\n') == 'NO\n'
    assert solve('1\n2\naaab\naaabb\n') == 'NO\n'
    assert solve('1\n2\naaa\nbbb\n') == 'NO\n'
    assert solve('1\n2\naa\na\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
