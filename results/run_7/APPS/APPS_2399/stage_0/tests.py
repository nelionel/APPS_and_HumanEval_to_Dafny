import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 2\nXX......XX...X\n4 2\nX...X.X..X\n5 3\n.......X..X\n') == 'YES\nNO\nYES\n'
    assert solve('6\n5 4\n...............\n5 4\n...............X.....\n5 4\n...............X....\n5 4\n...............X.....X....\n5 4\n...................\n5 4\n...................X.....\n') == 'YES\nYES\nNO\nNO\nYES\nNO\n'
    assert solve('7\n240501 42869\nXX.X.X.X.X.X...\n251441 50561\nX\n247719 194141\nXX..X.XX..\n208260 86427\n....XXX.X..\n290966 269978\n.X.\n298577 171094\nX.X.XX.X..X.XXX..X\n157525 2199\n...XX.X..X...X.XXX.XX.X..XXXX..X\n') == 'NO\nNO\nNO\nNO\nNO\nNO\nNO\n'
    print('OK')

if __name__ == '__main__':
    main()
