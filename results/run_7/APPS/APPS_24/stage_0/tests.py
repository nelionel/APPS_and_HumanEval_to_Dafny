import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('XX.XX.....\n.....OOOO.\n..........\n..........\n..........\n..........\n..........\n..........\n..........\n..........\n') == 'YES\n'
    assert solve('XXOXX.....\nOO.O......\n..........\n..........\n..........\n..........\n..........\n..........\n..........\n..........\n') == 'NO\n'
    assert solve('XO........\n.XO.......\n..XO......\n....O.....\n....X.....\n..........\n..........\n..........\n..........\n..........\n') == 'YES\n'
    assert solve('..X....XX.\n..........\n..........\nX..O..OO..\n....O.....\nX..O.....O\nO....OX..X\n..X....X.X\nO........O\n..........\n') == 'NO\n'
    assert solve('O.......O.\n.....O.X..\n......O...\n....X.O...\n.O.O.....X\n.XO.....XX\n...X...X.O\n........O.\n........O.\n.X.X.....X\n') == 'NO\n'
    assert solve('....OX....\n..........\n.O..X...X.\nXXO..XO..O\nO.......X.\n...XX.....\n..O.O...OX\n.........X\n.....X..OO\n........O.\n') == 'NO\n'
    assert solve('..O..X.X..\n.O..X...O.\n........O.\n...O..O...\nX.XX....X.\n..O....O.X\n..X.X....O\n......X..X\nO.........\n..X.O...OO\n') == 'NO\n'
    assert solve('..........\n..........\n..X.......\n..O.......\n..........\n..........\n..........\n..........\n..........\n..........\n') == 'NO\n'
    assert solve('..........\n..........\n.........X\n..........\n..........\n..........\n..O.......\n..........\n..O...X...\n..........\n') == 'NO\n'
    assert solve('..........\n..........\n..........\n..........\n..........\nX.........\n.........X\n..........\n..O.......\n.O...X...O\n') == 'NO\n'
    assert solve('......X...\n..........\n..X....X..\n....O.....\n..........\nO.........\n.....O...X\n..........\n..........\nO.........\n') == 'NO\n'
    assert solve('..XOO.OOXO\nXOX.X...O.\n...X.....X\nO.O.......\n.O.X..OO..\n.XXO.....X\n..OXX.X..X\nOO..X..XO.\nX..O.....X\n.O...XO...\n') == 'NO\n'
    assert solve('.OXXOOOXXO\nXOX.O.X.O.\nXX.X...OXX\nOOOX......\nX.OX.X.O..\nX.O...O.O.\n.OXOXOO...\nOO.XOOX...\nO..XX...XX\nXX.OXXOOXO\n') == 'YES\n'
    assert solve('.OX.XX.OOO\n..OXXOXOO.\nX..XXXOO.X\nXOX.O.OXOX\nO.O.X.XX.O\nOXXXOXXOXX\nO.OOO...XO\nO.X....OXX\nXO...XXO.O\nXOX.OOO.OX\n') == 'YES\n'
    assert solve('....X.....\n...X.OOOO.\n..X.......\n.X........\n..........\n..........\n..........\n..........\n..........\n..........\n') == 'YES\n'
    assert solve('..........\n.....OOOO.\n..........\n.....X....\n....X.....\n..........\n..X.......\n.X........\n..........\n..........\n') == 'YES\n'
    assert solve('....X.....\n...X......\n..........\n.X........\nX.........\n..........\n..........\n..........\n..........\n......OOOO\n') == 'YES\n'
    assert solve('..........\n..........\n..........\n.OOO.OOO..\n.XXX.XXX..\n..........\n..........\n..........\n..........\n..........\n') == 'YES\n'
    assert solve('..........\n..........\n..........\n..........\n..........\n....X.....\n...X.....O\n.........O\n.X.......O\nX........O\n') == 'YES\n'
    assert solve('.........X\n........X.\n.......X..\n..........\n.....X....\n....OOOO..\n..........\n..........\n..........\n..........\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
