import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\nj......\n') == 'jolteon\n'
    assert solve('7\n...feon\n') == 'leafeon\n'
    assert solve('7\n.l.r.o.\n') == 'flareon\n'
    assert solve('6\n.s..o.\n') == 'espeon\n'
    assert solve('7\n.mb....\n') == 'umbreon\n'
    assert solve('7\nglaceon\n') == 'glaceon\n'
    assert solve('7\n.y.....\n') == 'sylveon\n'
    assert solve('8\n.a.o.e.n\n') == 'vaporeon\n'
    assert solve('6\n......\n') == 'espeon\n'
    assert solve('8\n........\n') == 'vaporeon\n'
    assert solve('6\n..p...\n') == 'espeon\n'
    assert solve('7\n.laceon\n') == 'glaceon\n'
    assert solve('8\n..p.....\n') == 'vaporeon\n'
    assert solve('7\n..lveon\n') == 'sylveon\n'
    assert solve('7\n.l.ceon\n') == 'glaceon\n'
    assert solve('7\n.l.c...\n') == 'glaceon\n'
    assert solve('7\n..b....\n') == 'umbreon\n'
    assert solve('7\n..areon\n') == 'flareon\n'
    assert solve('7\n..ar...\n') == 'flareon\n'
    assert solve('7\n..lv...\n') == 'sylveon\n'
    print('OK')

if __name__ == '__main__':
    main()
