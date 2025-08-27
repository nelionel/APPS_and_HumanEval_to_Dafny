import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('00\n00\n') == '1'
    assert solve('00X00X0XXX0\n0XXX0X00X00\n') == '4'
    assert solve('0X0X0\n0X0X0\n') == '0'
    assert solve('0XXX0\n00000\n') == '2'
    assert solve('0\n0\n') == '0'
    assert solve('0\nX\n') == '0'
    assert solve('X\n0\n') == '0'
    assert solve('XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\nXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n') == '0'
    assert solve('0000X0XX000X0XXXX0X0XXXX000X0X0XX000XXX0X00XX00XX00X0000XX0XX00X0X00X0X00X0XX000XX00XXXXXXXXXXXXXXX0\nX00XX0XX00XXXX00XXXX00XX0000000000XXX0X00XX0XX00XXX00X00X0XX0000X00XXXXXXX00X00000XXX00XXX00XXX0X0XX\n') == '18'
    assert solve('X\nX\n') == '0'
    assert solve('X0\n00\n') == '1'
    assert solve('0X\n00\n') == '1'
    assert solve('00\nX0\n') == '1'
    assert solve('00\n0X\n') == '1'
    assert solve('XX\nXX\n') == '0'
    assert solve('0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000\n0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000\n') == '66'
    assert solve('00000\n00000\n') == '3'
    assert solve('00000000\nXXXXXXXX\n') == '0'
    assert solve('X00X0XXXX0\nX0XXX0XX00\n') == '2'
    assert solve('00000XX0000000000000\n0X00000XX0000X00X000\n') == '10'
    print('OK')

if __name__ == '__main__':
    main()
