import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\nS...\n....\n..S.\n') == '8\n'
    assert solve('2 2\n..\n..\n') == '4\n'
    assert solve('2 2\nSS\nSS\n') == '0\n'
    assert solve('7 3\nS..\nS..\nS..\nS..\nS..\nS..\nS..\n') == '14\n'
    assert solve('3 5\n..S..\nSSSSS\n..S..\n') == '0\n'
    assert solve('10 10\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\nSSSSSSSSSS\n') == '0\n'
    assert solve('10 10\n.....SSSSS\n.....SSSSS\n.....SSSSS\n.....SSSSS\n.....SSSSS\n..........\n..........\n..........\n..........\n..........\n') == '75\n'
    assert solve('10 10\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\nS...SSSSSS\n') == '30\n'
    assert solve('10 10\nSSSSSSSSSS\n..........\n..........\n..........\n..........\n..........\n..........\n..........\n..........\n..........\n') == '90\n'
    assert solve('8 9\n.........\n.........\n.........\n.........\n.........\n.........\nSSSSSSSSS\n.........\n') == '63\n'
    assert solve('5 6\nSSSSSS\n......\nSSSSSS\nSSSSSS\n......\n') == '12\n'
    assert solve('10 10\n....S..S..\n....S..S..\n....S..S..\n....S..S..\n....S..S..\n....S..S..\n....S..S..\n....S..S..\n....S..S..\n....S..S..\n') == '80\n'
    assert solve('9 5\nSSSSS\nSSSSS\nSSSSS\nSSSSS\nSSSSS\nSSSSS\nSSSSS\nSSSSS\nSSSSS\n') == '0\n'
    assert solve('9 9\n...S.....\nS.S.....S\n.S....S..\n.S.....SS\n.........\n..S.S..S.\n.SS......\n....S....\n..S...S..\n') == '17\n'
    assert solve('5 6\nSSSSSS\nSSSSSS\nSSSSSS\nSS.S..\nS.S.SS\n') == '0\n'
    assert solve('9 8\n........\n.......S\n........\nS.......\n........\n........\nS.......\n........\n.......S\n') == '64\n'
    assert solve('9 7\n......S\n......S\nS.S.S..\n.......\n.......\n.S.....\n.S....S\n..S....\n.S....S\n') == '28\n'
    assert solve('10 10\n..S..SS..S\nS.........\n.S.......S\n....S.....\n.S........\n...S.SS...\n.....S..S.\n......S...\n..S....SS.\n...S......\n') == '0\n'
    assert solve('10 10\n.......S..\n..........\n.S........\nS..S......\nS....S....\nS......S..\n.......S..\n..S.......\n.....S....\n...S.S....\n') == '46\n'
    assert solve('10 6\n...S..\n.....S\n...S..\n.S....\n......\n......\n.S....\n.S...S\n......\n......\n') == '42\n'
    print('OK')

if __name__ == '__main__':
    main()
