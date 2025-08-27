import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10:00\n11:00\n') == '10:30\n'
    assert solve('11:10\n11:12\n') == '11:11\n'
    assert solve('01:02\n03:02\n') == '02:02\n'
    assert solve('00:00\n23:58\n') == '11:59\n'
    assert solve('00:01\n23:59\n') == '12:00\n'
    assert solve('00:00\n00:02\n') == '00:01\n'
    assert solve('23:57\n23:59\n') == '23:58\n'
    assert solve('11:40\n12:22\n') == '12:01\n'
    assert solve('05:05\n05:55\n') == '05:30\n'
    assert solve('21:12\n22:24\n') == '21:48\n'
    assert solve('09:12\n09:14\n') == '09:13\n'
    assert solve('09:10\n09:12\n') == '09:11\n'
    assert solve('00:00\n00:18\n') == '00:09\n'
    assert solve('09:54\n09:56\n') == '09:55\n'
    assert solve('10:35\n11:55\n') == '11:15\n'
    assert solve('00:01\n00:03\n') == '00:02\n'
    assert solve('15:15\n15:17\n') == '15:16\n'
    assert solve('12:12\n12:14\n') == '12:13\n'
    assert solve('09:24\n09:26\n') == '09:25\n'
    assert solve('08:08\n10:10\n') == '09:09\n'
    print('OK')

if __name__ == '__main__':
    main()
