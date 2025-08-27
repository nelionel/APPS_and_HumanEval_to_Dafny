import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 6\n..S...\n..S.W.\n.S....\n..W...\n...W..\n......\n') == 'Yes\nDDSDDD\nDDSDWD\nDSDDDD\nDDWDDD\nDDDWDD\nDDDDDD\n'
    assert solve('1 2\nSW\n') == 'No\n'
    assert solve('5 5\n.S...\n...S.\nS....\n...S.\n.S...\n') == 'Yes\nDSDDD\nDDDSD\nSDDDD\nDDDSD\nDSDDD\n'
    assert solve('10 10\n....W.W.W.\n.........S\n.S.S...S..\nW.......SS\n.W..W.....\n.W...W....\nS..S...S.S\n....W...S.\n..S..S.S.S\nSS.......S\n') == 'Yes\nDDDDWDWDWD\nDDDDDDDDDS\nDSDSDDDSDD\nWDDDDDDDSS\nDWDDWDDDDD\nDWDDDWDDDD\nSDDSDDDSDS\nDDDDWDDDSD\nDDSDDSDSDS\nSSDDDDDDDS\n'
    assert solve('10 10\n....W.W.W.\n...W.....S\n.S.S...S..\nW......WSS\n.W..W.....\n.W...W....\nS..S...S.S\n...WWW..S.\n..S..S.S.S\nSS.......S\n') == 'No\n'
    assert solve('1 50\nW...S..............W.....S..S...............S...W.\n') == 'Yes\nWDDDSDDDDDDDDDDDDDDWDDDDDSDDSDDDDDDDDDDDDDDDSDDDWD\n'
    assert solve('2 4\n...S\n...W\n') == 'No\n'
    assert solve('4 2\n..\n..\n..\nSW\n') == 'No\n'
    assert solve('4 2\n..\n..\n..\nWS\n') == 'No\n'
    assert solve('2 4\n...W\n...S\n') == 'No\n'
    assert solve('50 1\nS\n.\n.\n.\n.\n.\n.\nS\n.\n.\n.\n.\n.\n.\n.\n.\nS\n.\nW\n.\nS\n.\n.\n.\n.\nS\n.\n.\n.\n.\n.\n.\n.\nW\n.\n.\n.\nW\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n') == 'Yes\nS\nD\nD\nD\nD\nD\nD\nS\nD\nD\nD\nD\nD\nD\nD\nD\nS\nD\nW\nD\nS\nD\nD\nD\nD\nS\nD\nD\nD\nD\nD\nD\nD\nW\nD\nD\nD\nW\nD\nD\nD\nD\nD\nD\nD\nD\nD\nD\nD\nD\n'
    assert solve('4 4\nW..S\nW..S\nW..S\nW..S\n') == 'Yes\nWDDS\nWDDS\nWDDS\nWDDS\n'
    assert solve('4 4\nSSSS\n....\n....\nWWWW\n') == 'Yes\nSSSS\nDDDD\nDDDD\nWWWW\n'
    assert solve('4 4\nWWWW\n....\n....\nSSSS\n') == 'Yes\nWWWW\nDDDD\nDDDD\nSSSS\n'
    assert solve('4 4\nS..W\nS..W\nS..W\nS..W\n') == 'Yes\nSDDW\nSDDW\nSDDW\nSDDW\n'
    assert solve('1 1\n.\n') == 'Yes\nD\n'
    assert solve('1 1\nW\n') == 'Yes\nW\n'
    assert solve('1 1\nS\n') == 'Yes\nS\n'
    assert solve('4 2\n..\n..\n.W\n.S\n') == 'No\n'
    assert solve('4 2\n..\n..\n.S\n.W\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
