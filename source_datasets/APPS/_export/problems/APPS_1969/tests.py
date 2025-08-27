import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n.....\n.XXX.\n.XXX.\n.XXX.\n.....\n') == '1\n'
    assert solve('2\nXX\nXX\n') == '0\n'
    assert solve('6\n......\nX.X.X.\n.X.X.X\nX.X.X.\n.X.X.X\n......\n') == '4\n'
    assert solve('1\nX\n') == '0\n'
    assert solve('1\n.\n') == '0\n'
    assert solve('2\n.X\nX.\n') == '0\n'
    assert solve('2\n..\n..\n') == '0\n'
    assert solve('3\n...\n.X.\n...\n') == '0\n'
    assert solve('14\nXXX.XXXXX..X.X\nX..XX..X...X..\n.....X.XX..XXX\n.X..X..XXX.XX.\n...XXXX.XX..XX\n.X..XX...XXX..\nXX.XX.XX..XXX.\n.X..X.....X.XX\n...XXX...XX.XX\nXXX.XX.XX.X.XX\nX.XXXX..XX.XX.\n.X.XX....X....\nX..XX..X.XX.X.\n..X...XX....XX\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
