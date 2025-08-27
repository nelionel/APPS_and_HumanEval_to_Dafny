import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('15 3\ncccaabababaccbc\n') == 'cccbbabaccbc\n'
    assert solve('15 9\ncccaabababaccbc\n') == 'cccccc\n'
    assert solve('1 1\nu\n') == '\n'
    assert solve('5 2\nzyzyx\n') == 'zzy\n'
    assert solve('4 3\nhack\n') == 'k\n'
    assert solve('4 3\nzzzz\n') == 'z\n'
    assert solve('6 5\naaccdd\n') == 'd\n'
    assert solve('2 1\nzz\n') == 'z\n'
    assert solve('26 26\nabcdefghijklmnopqrstuvwxyz\n') == '\n'
    assert solve('14 5\nhxehmvkybeklnj\n') == 'xmvkyklnj\n'
    print('OK')

if __name__ == '__main__':
    main()
