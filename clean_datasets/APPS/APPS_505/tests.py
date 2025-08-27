import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 2\n.**\nX..\n') == 'RL\n'
    assert solve('5 6 14\n..***.\n*...X.\n..*...\n..*.**\n....*.\n') == 'DLDDLLLRRRUURU\n'
    assert solve('3 3 4\n***\n*X*\n***\n') == 'IMPOSSIBLE\n'
    assert solve('1 1 1\nX\n') == 'IMPOSSIBLE\n'
    assert solve('1 2 2\nX.\n') == 'RL\n'
    assert solve('1 5 4\n.X**.\n') == 'LRLR\n'
    assert solve('1 10 1\n........X.\n') == 'IMPOSSIBLE\n'
    assert solve('1 20 10\n*.*..............*.X\n') == 'LRLRLRLRLR\n'
    assert solve('1 25 24\n..*.....X.*.**..*.*..*...\n') == 'LLLLLRLRLRLRLRLRLRLRRRRR\n'
    assert solve('2 1 1\nX\n.\n') == 'IMPOSSIBLE\n'
    assert solve('2 2 2\nX*\n.*\n') == 'DU\n'
    assert solve('2 5 2\n.....\n*.*.X\n') == 'LR\n'
    assert solve('2 10 4\n******....\n*.****.*X*\n') == 'UDUD\n'
    assert solve('2 20 26\n.****..*.**.**.*....\n.*.*.*.*...*.****..X\n') == 'LLRLRLRLRLRLRLRLRLRLRLRLRR\n'
    assert solve('2 25 46\n.*...***X....*..*........\n.....*...**.**.*....*...*\n') == 'DLLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRRU\n'
    assert solve('5 1 2\n*\n.\nX\n*\n.\n') == 'UD\n'
    assert solve('5 2 8\n..\n.*\nX.\n..\n*.\n') == 'DRDUDULU\n'
    assert solve('5 5 12\n..**.\n***..\n..X*.\n....*\n**..*\n') == 'DDRLRLRLRLUU\n'
    assert solve('5 10 42\n..**.**.**\n......*..*\n..**...X..\n*.......*.\n......*.**\n') == 'DDUDUDUDUDUDUDUDUDUDUDUDUDUDUDUDUDUDUDUDUU\n'
    assert solve('5 20 96\n..............*.....\n........*...*.......\n.............*......\n.................*..\n....*.*......X......\n') == 'LLLLLLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRLRRRRRR\n'
    print('OK')

if __name__ == '__main__':
    main()
