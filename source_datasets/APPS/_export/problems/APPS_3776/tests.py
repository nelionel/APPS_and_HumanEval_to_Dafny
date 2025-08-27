import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('24\n17:30\n') == '17:30\n'
    assert solve('12\n17:30\n') == '07:30\n'
    assert solve('24\n99:99\n') == '09:09\n'
    assert solve('12\n05:54\n') == '05:54\n'
    assert solve('12\n00:05\n') == '01:05\n'
    assert solve('24\n23:80\n') == '23:00\n'
    assert solve('24\n73:16\n') == '03:16\n'
    assert solve('12\n03:77\n') == '03:07\n'
    assert solve('12\n47:83\n') == '07:03\n'
    assert solve('24\n23:88\n') == '23:08\n'
    assert solve('24\n51:67\n') == '01:07\n'
    assert solve('12\n10:33\n') == '10:33\n'
    assert solve('12\n00:01\n') == '01:01\n'
    assert solve('12\n07:74\n') == '07:04\n'
    assert solve('12\n00:60\n') == '01:00\n'
    assert solve('24\n08:32\n') == '08:32\n'
    assert solve('24\n42:59\n') == '02:59\n'
    assert solve('24\n19:87\n') == '19:07\n'
    assert solve('24\n26:98\n') == '06:08\n'
    assert solve('12\n12:91\n') == '12:01\n'
    print('OK')

if __name__ == '__main__':
    main()
