import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('xx..\n.oo.\nx...\noox.\n') == 'YES\n'
    assert solve('x.ox\nox..\nx.o.\noo.x\n') == 'NO\n'
    assert solve('x..x\n..oo\no...\nx.xo\n') == 'YES\n'
    assert solve('o.x.\no...\n.x..\nooxx\n') == 'NO\n'
    assert solve('.xox\no.x.\nx.o.\n..o.\n') == 'YES\n'
    assert solve('o.oo\n.x.o\nx.x.\n.x..\n') == 'YES\n'
    assert solve('.xx.\n.xoo\n.oox\n....\n') == 'YES\n'
    assert solve('xxox\no.x.\nx.oo\nxo.o\n') == 'YES\n'
    assert solve('.xox\n.x..\nxoo.\noox.\n') == 'NO\n'
    assert solve('.oxx\nx...\n.o..\no...\n') == 'NO\n'
    assert solve('...x\n.x.o\n.o..\n.x.o\n') == 'NO\n'
    assert solve('oo.x\nxo.o\no.xx\n.oxx\n') == 'YES\n'
    assert solve('.x.o\n..o.\n..ox\nxox.\n') == 'NO\n'
    assert solve('....\n.x..\nx...\n..oo\n') == 'YES\n'
    assert solve('....\n....\n.x.o\n..xo\n') == 'YES\n'
    assert solve('xo.x\n...o\n.oox\nx...\n') == 'NO\n'
    assert solve('o..o\nx..x\n.o.x\nxo..\n') == 'YES\n'
    assert solve('ox.o\nx..x\nx..o\noo.x\n') == 'NO\n'
    assert solve('.xox\n.x.o\nooxo\n..x.\n') == 'YES\n'
    assert solve('x..o\no..o\n..x.\nx.xo\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
