import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 10\n') == '108.395919545675'
    assert solve('5 1\n') == '1.122569941449'
    assert solve('7 1000\n') == '1083959.195456745256'
    assert solve('11 1000000000\n') == '1061689977712182980.125000000000'
    assert solve('999999937 1\n') == '1.047197551197'
    assert solve('999999929 2\n') == '4.188790204786'
    assert solve('999999929 1000000000\n') == '1047197551196597556.500000000000'
    assert solve('603530531 585244\n') == '358676198261.124618709087'
    assert solve('7369339 31415926\n') == '1033542520749354.968872070312'
    assert solve('2341 5001\n') == '26190419.663812126875'
    print('OK')

if __name__ == '__main__':
    main()
