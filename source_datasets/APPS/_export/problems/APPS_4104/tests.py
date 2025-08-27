import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8-7+6-5+4-3+2-1-0\n') == '4\n'
    assert solve('2+2\n') == '-46\n'
    assert solve('112-37\n') == '375\n'
    assert solve('255+255+255+255+255+255+255+255+255+255\n') == '-42450\n'
    assert solve('0-255-255-255-255-255-255-255-255-255\n') == '24705\n'
    assert solve('0+0+0+0+0+0+0+0+0+0\n') == '-450\n'
    assert solve('0-0-0-0-0-0-0-0-0-0\n') == '270\n'
    assert solve('0+100+100+100+100+100+100+100+100+100\n') == '-44100\n'
    assert solve('255-100-100-100-100-100-100-100-100-100\n') == '26355\n'
    assert solve('45+5\n') == '0\n'
    assert solve('23+6-9\n') == '0\n'
    assert solve('123+234-56-78-90\n') == '-3967\n'
    assert solve('97+67+12+9+42+45+13\n') == '-2265\n'
    assert solve('9-109-22+23-87+27-40+10\n') == '2211\n'
    assert solve('66-165-34+209+76\n') == '-2048\n'
    assert solve('150+222-3-90-248-187+198\n') == '-3628\n'
    assert solve('136+90-200+6-102\n') == '5380\n'
    assert solve('255-12-34-56-69-78-90\n') == '1716\n'
    assert solve('243-173+90-56+78-53+53-21\n') == '2561\n'
    assert solve('131+49+249+71-251-61+159-111+51\n') == '-4913\n'
    print('OK')

if __name__ == '__main__':
    main()
