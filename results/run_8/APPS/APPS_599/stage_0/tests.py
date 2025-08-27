import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('revive\n') == 'reviver\n'
    assert solve('ee\n') == 'eee\n'
    assert solve('kitayuta\n') == 'NA\n'
    assert solve('evima\n') == 'NA\n'
    assert solve('a\n') == 'aa\n'
    assert solve('yutampo\n') == 'NA\n'
    assert solve('fft\n') == 'tfft\n'
    assert solve('shuseki\n') == 'NA\n'
    assert solve('lsdijfjisl\n') == 'lsdijfjidsl\n'
    assert solve('ewcdcwerp\n') == 'NA\n'
    assert solve('noon\n') == 'nooon\n'
    assert solve('add\n') == 'adda\n'
    assert solve('iq\n') == 'qiq\n'
    assert solve('hogloid\n') == 'NA\n'
    assert solve('yosupo\n') == 'NA\n'
    assert solve('stat\n') == 'stats\n'
    assert solve('level\n') == 'levvel\n'
    assert solve('iwiwi\n') == 'iwiiwi\n'
    assert solve('racecar\n') == 'raceecar\n'
    assert solve('dog\n') == 'NA\n'
    print('OK')

if __name__ == '__main__':
    main()
