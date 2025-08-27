import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6\nX...XX\n...XX.\n.X..X.\n......\n1 6\n2 2\n') == 'YES\n'
    assert solve('5 4\n.X..\n...X\nX.X.\n....\n.XX.\n5 3\n1 1\n') == 'NO\n'
    assert solve('4 7\n..X.XX.\n.XX..X.\nX...X..\nX......\n2 2\n1 6\n') == 'YES\n'
    assert solve('5 3\n.XX\n...\n.X.\n.X.\n...\n1 3\n4 1\n') == 'YES\n'
    assert solve('1 1\nX\n1 1\n1 1\n') == 'NO\n'
    assert solve('1 6\n.X...X\n1 2\n1 5\n') == 'NO\n'
    assert solve('7 1\nX\n.\n.\n.\nX\n.\n.\n5 1\n3 1\n') == 'YES\n'
    assert solve('1 2\nXX\n1 1\n1 1\n') == 'NO\n'
    assert solve('2 1\n.\nX\n2 1\n2 1\n') == 'YES\n'
    assert solve('3 4\n.X..\n..XX\n..X.\n1 2\n3 4\n') == 'NO\n'
    assert solve('3 5\n.X.XX\nX...X\nX.X..\n2 1\n1 5\n') == 'NO\n'
    assert solve('3 2\n..\nX.\n.X\n3 2\n3 1\n') == 'NO\n'
    assert solve('3 4\nXX.X\nX...\n.X.X\n1 2\n1 1\n') == 'YES\n'
    assert solve('1 2\nX.\n1 1\n1 2\n') == 'NO\n'
    assert solve('2 1\nX\nX\n2 1\n1 1\n') == 'YES\n'
    assert solve('2 2\nXX\nXX\n1 1\n2 2\n') == 'NO\n'
    assert solve('2 2\n..\n.X\n2 2\n1 1\n') == 'YES\n'
    assert solve('2 2\n.X\n.X\n1 2\n2 2\n') == 'YES\n'
    assert solve('2 2\n..\nXX\n2 1\n1 1\n') == 'YES\n'
    assert solve('4 2\nX.\n.X\n.X\nXX\n2 2\n3 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
