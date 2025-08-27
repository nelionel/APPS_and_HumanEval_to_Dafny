import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nrivest\nshamir\nadleman\n') == 'bcdefghijklmnopqrsatuvwxyz\n'
    assert solve('10\ntourist\npetr\nwjmzbmr\nyeputons\nvepifanov\nscottwu\noooooooooooooooo\nsubscriber\nrowdark\ntankengineer\n') == 'Impossible\n'
    assert solve('10\npetr\negor\nendagorion\nfeferivan\nilovetanyaromanova\nkostka\ndmitriyh\nmaratsnowbear\nbredorjaguarturnik\ncgyforever\n') == 'aghjlnopefikdmbcqrstuvwxyz\n'
    assert solve('7\ncar\ncare\ncareful\ncarefully\nbecarefuldontforgetsomething\notherwiseyouwillbehacked\ngoodluck\n') == 'acbdefhijklmnogpqrstuvwxyz\n'
    assert solve('2\na\naa\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('6\nax\nay\nby\nbz\ncz\ncx\n') == 'Impossible\n'
    assert solve('4\nax\nay\nby\nbx\n') == 'Impossible\n'
    assert solve('4\nax\nay\nby\nbz\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('1\na\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('1\nzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('2\naa\na\n') == 'Impossible\n'
    assert solve('5\naaaaa\naaaa\naaa\naa\na\n') == 'Impossible\n'
    assert solve('2\nanud\nanu\n') == 'Impossible\n'
    assert solve('8\nwa\nwb\nxc\nxd\nyb\nyc\nzd\nza\n') == 'Impossible\n'
    print('OK')

if __name__ == '__main__':
    main()
