import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1'
    assert solve('2\n') == '5'
    assert solve('3\n') == '13'
    assert solve('11\n') == '221'
    assert solve('21\n') == '841'
    assert solve('31\n') == '1861'
    assert solve('41\n') == '3281'
    assert solve('51\n') == '5101'
    assert solve('100\n') == '19801'
    assert solve('34\n') == '2245'
    assert solve('25\n') == '1201'
    assert solve('37\n') == '2665'
    assert solve('39\n') == '2965'
    assert solve('78\n') == '12013'
    assert solve('87\n') == '14965'
    assert solve('26\n') == '1301'
    assert solve('8\n') == '113'
    assert solve('94\n') == '17485'
    assert solve('68\n') == '9113'
    assert solve('90\n') == '16021'
    print('OK')

if __name__ == '__main__':
    main()
