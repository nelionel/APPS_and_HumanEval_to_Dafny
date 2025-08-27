import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('23:59\n10\n') == '00:09\n'
    assert solve('20:20\n121\n') == '22:21\n'
    assert solve('10:10\n0\n') == '10:10\n'
    assert solve('12:34\n10000\n') == '11:14\n'
    assert solve('00:00\n10000\n') == '22:40\n'
    assert solve('00:00\n1440\n') == '00:00\n'
    assert solve('23:59\n8640\n') == '23:59\n'
    assert solve('10:01\n0\n') == '10:01\n'
    assert solve('04:05\n0\n') == '04:05\n'
    assert solve('02:59\n1\n') == '03:00\n'
    assert solve('05:15\n10\n') == '05:25\n'
    assert solve('03:10\n20\n') == '03:30\n'
    assert solve('09:11\n0\n') == '09:11\n'
    assert solve('19:00\n0\n') == '19:00\n'
    assert solve('23:59\n1\n') == '00:00\n'
    assert solve('11:59\n1\n') == '12:00\n'
    assert solve('19:34\n566\n') == '05:00\n'
    assert solve('00:01\n59\n') == '01:00\n'
    assert solve('03:30\n0\n') == '03:30\n'
    assert solve('22:30\n30\n') == '23:00\n'
    print('OK')

if __name__ == '__main__':
    main()
