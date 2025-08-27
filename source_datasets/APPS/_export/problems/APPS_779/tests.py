import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1\n'
    assert solve('10\n') == '3\n'
    assert solve('3\n') == '1\n'
    assert solve('4\n') == '2\n'
    assert solve('6\n') == '3\n'
    assert solve('13\n') == '1\n'
    assert solve('100000\n') == '35\n'
    assert solve('1024\n') == '10\n'
    assert solve('99999\n') == '11\n'
    assert solve('10007\n') == '1\n'
    assert solve('4096\n') == '12\n'
    assert solve('65536\n') == '16\n'
    assert solve('40320\n') == '95\n'
    assert solve('30030\n') == '63\n'
    assert solve('161\n') == '3\n'
    assert solve('1000\n') == '15\n'
    assert solve('10000\n') == '24\n'
    assert solve('777\n') == '7\n'
    assert solve('121\n') == '2\n'
    assert solve('25\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
