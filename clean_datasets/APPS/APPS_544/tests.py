import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n6\nabccba\n2\ncf\n4\nadfa\n8\nabaazaba\n2\nml\n') == 'YES\nNO\nYES\nNO\nNO\n'
    assert solve('1\n2\nay\n') == 'NO\n'
    assert solve('1\n2\nae\n') == 'NO\n'
    assert solve('1\n2\nya\n') == 'NO\n'
    assert solve('1\n2\nzb\n') == 'NO\n'
    assert solve('1\n4\nzddb\n') == 'NO\n'
    assert solve('1\n2\nbz\n') == 'NO\n'
    assert solve('1\n2\nab\n') == 'NO\n'
    assert solve('3\n2\nbz\n2\nyz\n2\nab\n') == 'NO\nNO\nNO\n'
    assert solve('1\n4\nauuy\n') == 'NO\n'
    assert solve('2\n2\nax\n2\nxa\n') == 'NO\nNO\n'
    assert solve('1\n4\nabfa\n') == 'NO\n'
    assert solve('1\n2\nbf\n') == 'NO\n'
    assert solve('1\n4\nauux\n') == 'NO\n'
    assert solve('2\n2\nzb\n2\nza\n') == 'NO\nNO\n'
    assert solve('1\n4\nabzy\n') == 'NO\n'
    assert solve('1\n2\nyz\n') == 'NO\n'
    assert solve('3\n2\nbz\n2\naz\n2\nae\n') == 'NO\nNO\nNO\n'
    assert solve('2\n2\nzb\n2\nbz\n') == 'NO\nNO\n'
    assert solve('5\n6\naaaaaa\n2\nff\n4\nabab\n8\nababbaba\n2\naz\n') == 'YES\nYES\nNO\nYES\nNO\n'
    print('OK')

if __name__ == '__main__':
    main()
