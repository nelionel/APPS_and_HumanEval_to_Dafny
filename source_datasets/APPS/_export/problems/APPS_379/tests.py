import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\nXXX\nXXX\n') == 'YES\n'
    assert solve('2 2\n.X\nXX\n') == 'NO\n'
    assert solve('5 5\n.....\n..X..\n.....\n.....\n.....\n') == 'YES\n'
    assert solve('1 500\n.XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX.\n') == 'YES\n'
    assert solve('10 1\n.\n.\n.\n.\nX\n.\n.\n.\n.\n.\n') == 'YES\n'
    assert solve('8 5\nXX.XX\nX.XXX\nX.XXX\nXXX.X\nXX.XX\nXX..X\nXXX.X\nXXXX.\n') == 'NO\n'
    assert solve('2 3\nX..\n...\n') == 'YES\n'
    assert solve('6 8\nXXXXXX..\nXXXXXXXX\n.X.X..X.\n.XXXX..X\nXX.XXXXX\nX...X..X\n') == 'NO\n'
    assert solve('10 2\n.X\n.X\nXX\nXX\nX.\nXX\nX.\nX.\n..\n..\n') == 'NO\n'
    assert solve('1 1\nX\n') == 'YES\n'
    assert solve('3 3\nXXX\nX.X\nX..\n') == 'NO\n'
    assert solve('3 3\nXX.\nXXX\n.XX\n') == 'NO\n'
    assert solve('4 4\nXXXX\nXXXX\nXX..\nXX..\n') == 'NO\n'
    assert solve('3 3\nX.X\nX.X\nXXX\n') == 'NO\n'
    assert solve('3 2\nX.\nXX\n.X\n') == 'NO\n'
    assert solve('2 1\nX\nX\n') == 'YES\n'
    assert solve('1 2\nXX\n') == 'YES\n'
    assert solve('2 3\n.XX\nXX.\n') == 'NO\n'
    assert solve('5 5\nXXX..\n.XXX.\n..XXX\nXXX..\n.XXX.\n') == 'NO\n'
    assert solve('2 4\nXX..\n.XX.\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
