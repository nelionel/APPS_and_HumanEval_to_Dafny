import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('05:50\n05:44\n') == '00:06\n'
    assert solve('00:00\n01:00\n') == '23:00\n'
    assert solve('00:01\n00:00\n') == '00:01\n'
    assert solve('23:59\n23:59\n') == '00:00\n'
    assert solve('23:44\n23:55\n') == '23:49\n'
    assert solve('00:00\n13:12\n') == '10:48\n'
    assert solve('12:00\n23:59\n') == '12:01\n'
    assert solve('12:44\n12:44\n') == '00:00\n'
    assert solve('05:55\n07:12\n') == '22:43\n'
    assert solve('07:12\n05:55\n') == '01:17\n'
    assert solve('22:22\n22:22\n') == '00:00\n'
    assert solve('22:22\n22:23\n') == '23:59\n'
    assert solve('23:24\n23:23\n') == '00:01\n'
    assert solve('00:00\n00:00\n') == '00:00\n'
    assert solve('23:30\n00:00\n') == '23:30\n'
    assert solve('01:00\n00:00\n') == '01:00\n'
    assert solve('05:44\n06:00\n') == '23:44\n'
    assert solve('00:00\n23:59\n') == '00:01\n'
    assert solve('21:00\n01:00\n') == '20:00\n'
    assert solve('21:21\n12:21\n') == '09:00\n'
    print('OK')

if __name__ == '__main__':
    main()
