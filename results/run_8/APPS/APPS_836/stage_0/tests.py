import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 6\nHSHSHS\n') == '1\n'
    assert solve('14 100\n...HHHSSS...SH\n') == '0\n'
    assert solve('23 50\nHHSS.......SSHHHHHHHHHH\n') == '8\n'
    assert solve('34 44\n.HHHSSS.........................HS\n') == '1\n'
    assert solve('34 45\n.HHHSSS.........................HS\n') == '0\n'
    assert solve('34 34\n.HHHSSS.........................HS\n') == '3\n'
    assert solve('34 33\n.HHHSSS.........................HS\n') == '3\n'
    assert solve('34 32\n.HHHSSS.........................HS\n') == '-1\n'
    assert solve('66 3\nHS................................................................\n') == '0\n'
    assert solve('66 1\nHS................................................................\n') == '1\n'
    assert solve('37 37\n..H..S..H..S..SSHHHHHSSSSSSSSSSSSS...\n') == '1\n'
    assert solve('2 3\nHS\n') == '0\n'
    assert solve('2 2\nHS\n') == '1\n'
    assert solve('162 108\nHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH............................................................SSSSSSSSSSSSSS\n') == '88\n'
    assert solve('162 300\nHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH............................................................SSSSSSSSSSSSSS\n') == '74\n'
    assert solve('162 209\nHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH............................................................SSSSSSSSSSSSSS\n') == '88\n'
    assert solve('162 210\nHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH............................................................SSSSSSSSSSSSSS\n') == '87\n'
    assert solve('162 50\nHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH............................................................SSSSSSSSSSSSSS\n') == '-1\n'
    assert solve('162 108\nHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH............................................................SSSSSSSSSSSSSH\n') == '-1\n'
    assert solve('162 162\nHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH............................................................SSSSSSSSSSSSSH\n') == '88\n'
    print('OK')

if __name__ == '__main__':
    main()
