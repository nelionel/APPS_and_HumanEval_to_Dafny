import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 7\n.......\n.......\n.BB.B..\n') == '2\n'
    assert solve('4 5\n..B..\n..B..\nB.B.B\nBBB.B\n') == '2\n'
    assert solve('4 6\n..B...\nB.B.BB\nBBB.BB\nBBBBBB\n') == '1\n'
    assert solve('1 1\nB\n') == '1\n'
    assert solve('10 7\n.......\n.......\n.......\n.......\n.......\n.......\n.......\n.......\n...B...\nB.BB.B.\n') == '3\n'
    assert solve('8 8\n........\n........\n........\n........\n.B......\n.B.....B\n.B.....B\n.BB...BB\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
