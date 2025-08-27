import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('14\n') == '6\n'
    assert solve('20\n') == '15\n'
    assert solve('8192\n') == '8191\n'
    assert solve('1000000\n') == '998677\n'
    assert solve('959806\n') == '239958\n'
    assert solve('1452\n') == '1206\n'
    assert solve('4\n') == '3\n'
    assert solve('6\n') == '3\n'
    assert solve('8\n') == '7\n'
    assert solve('9\n') == '7\n'
    assert solve('10\n') == '4\n'
    assert solve('12\n') == '6\n'
    assert solve('15\n') == '8\n'
    assert solve('16\n') == '11\n'
    assert solve('110880\n') == '55440\n'
    assert solve('166320\n') == '110879\n'
    assert solve('221760\n') == '110880\n'
    assert solve('277200\n') == '138600\n'
    assert solve('332640\n') == '166320\n'
    assert solve('498960\n') == '332639\n'
    print('OK')

if __name__ == '__main__':
    main()
