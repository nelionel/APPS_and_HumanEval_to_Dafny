import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ncteho\n') == 'techno\n'
    assert solve('erfdcoeocs\n') == 'codeforces\n'
    assert solve('z\n') == 'z\n'
    assert solve('bz\n') == 'bz\n'
    assert solve('tea\n') == 'eat\n'
    assert solve('code\n') == 'odce\n'
    assert solve('qwertyuioasdfghjklrtyuiodfghjklqwertyuioasdfssddxb\n') == 'dfogihujyktlrqlwkejrhtgyfudisoaaosidufystsrdedwxqb\n'
    assert solve('qwertyuioasdfghjklrtyuiodfghjklqwertyuioasdfssd\n') == 'odifugyhtjrkllkqjwhegrftdysuaiooiausydtfrseswdq\n'
    assert solve('testa\n') == 'steat\n'
    assert solve('abcdef\n') == 'cdbeaf\n'
    assert solve('abcdefg\n') == 'decfbga\n'
    assert solve('qwertyuioasdfghjklrtyuiodfghjklqwertyuioasdfssdda\n') == 'dfogihujyktlrqlwkejrhtgyfudisoaaosidufystsrdedwaq\n'
    assert solve('zqwertyuioasdfghjklrtyuiodfghjklqwertyuioasdfssd\n') == 'ioudyftgrhljkkjlhqgwfedrstayouiiuoyatsrdefwsqszd\n'
    assert solve('gecabdfh\n') == 'abcdefgh\n'
    assert solve('aechs\n') == 'chesa\n'
    print('OK')

if __name__ == '__main__':
    main()
