import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 30\n10 35\n05:20\n') == '5\n'
    assert solve('60 120\n24 100\n13:00\n') == '9\n'
    assert solve('30 60\n60 60\n22:30\n') == '2\n'
    assert solve('30 60\n10 60\n23:30\n') == '8\n'
    assert solve('5 45\n4 60\n21:00\n') == '26\n'
    assert solve('1 1\n1 1\n10:28\n') == '1\n'
    assert solve('4 1\n5 4\n18:40\n') == '1\n'
    assert solve('8 8\n1 1\n13:24\n') == '8\n'
    assert solve('20 4\n1 20\n06:20\n') == '23\n'
    assert solve('15 24\n23 6\n21:15\n') == '1\n'
    assert solve('30 19\n21 4\n10:30\n') == '1\n'
    assert solve('31 15\n36 25\n07:04\n') == '1\n'
    assert solve('24 3\n54 9\n18:12\n') == '0\n'
    assert solve('18 69\n62 54\n08:00\n') == '2\n'
    assert solve('33 58\n70 78\n22:36\n') == '2\n'
    assert solve('68 34\n84 78\n10:40\n') == '1\n'
    assert solve('15 14\n32 65\n05:45\n') == '2\n'
    assert solve('40 74\n100 42\n05:40\n') == '2\n'
    assert solve('65 49\n24 90\n07:10\n') == '6\n'
    assert solve('1 1\n1 1\n23:59\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
