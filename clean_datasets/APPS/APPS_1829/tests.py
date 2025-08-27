import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1\npolandball\nis\na\ncool\ncharacter\nnope\n') == 'YES'
    assert solve('2 2\nkremowka\nwadowicka\nkremowka\nwiedenska\n') == 'YES'
    assert solve('1 2\na\na\nb\n') == 'NO'
    assert solve('2 2\na\nb\nb\nc\n') == 'YES'
    assert solve('2 1\nc\na\na\n') == 'YES'
    assert solve('3 3\nab\nbc\ncd\ncd\ndf\nfg\n') == 'YES'
    assert solve('3 3\nc\na\nb\na\nd\ng\n') == 'YES'
    assert solve('1 1\naa\naa\n') == 'YES'
    assert solve('2 1\na\nb\na\n') == 'YES'
    assert solve('6 5\na\nb\nc\nd\ne\nf\nf\ne\nd\nz\ny\n') == 'YES'
    assert solve('3 2\na\nb\nc\nd\ne\n') == 'YES'
    print('OK')

if __name__ == '__main__':
    main()
