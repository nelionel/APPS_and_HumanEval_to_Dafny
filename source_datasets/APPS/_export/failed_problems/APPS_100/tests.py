import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 8\n..w..w..\n........\n........\n..w..w..\n') == '..w++w..\n..+..+..\n..+..+..\n..w++w..\n'
    assert solve('5 6\n......\n.w....\n......\n..w...\n......\n') == '......\n+w+...\n+.+...\n++w...\n......\n'
    assert solve('2 4\n....\n.w..\n') == '....\n.w..\n'
    assert solve('2 6\nw..w.w\n...w..\n') == '-1\n'
    assert solve('9 4\n....\n....\n....\n....\n....\n..w.\n....\n....\n.w..\n') == '....\n....\n....\n....\n....\n++w+\n+..+\n+..+\n+w++\n'
    assert solve('10 4\n....\n.w..\n....\n....\n.w..\n....\n....\n....\n....\n....\n') == '....\n+w++\n+..+\n+..+\n+w++\n....\n....\n....\n....\n....\n'
    assert solve('4 10\n..........\n..........\n.w..w.....\n..........\n') == '.++++.....\n.+..+.....\n.w..w.....\n.++++.....\n'
    assert solve('3 3\n...\nw.w\n...\n') == '+++\nw.w\n+++\n'
    assert solve('1 1\nw\n') == 'w\n'
    assert solve('2 1\nw\n.\n') == 'w\n.\n'
    assert solve('2 1\nw\nw\n') == '-1\n'
    assert solve('1 2\nww\n') == '-1\n'
    assert solve('2 2\nww\n..\n') == 'ww\n++\n'
    assert solve('2 2\n.w\n.w\n') == '+w\n+w\n'
    assert solve('2 2\n..\nww\n') == '++\nww\n'
    assert solve('2 2\nw.\nw.\n') == 'w+\nw+\n'
    assert solve('2 2\nw.\n.w\n') == 'w+\n+w\n'
    assert solve('2 2\n..\nw.\n') == '..\nw.\n'
    assert solve('3 3\n...\n..w\nw..\n') == '+++\n+.w\nw++\n'
    assert solve('3 3\n.w.\n..w\n...\n') == '.w+\n.+w\n...\n'
    print('OK')

if __name__ == '__main__':
    main()
