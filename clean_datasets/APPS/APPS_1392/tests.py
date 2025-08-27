import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 6\n1234560\n1234560\n1234560\n1234560\n1234560\n1234560\n1234560\n1234560\n1234560\n1234560\n') == '10\n'
    assert solve('2 1\n1\n10\n') == '1\n'
    assert solve('1 0\n1000000000\n') == '1\n'
    assert solve('1 1\n1000000000\n') == '1\n'
    assert solve('6 0\n10\n102\n120\n1032\n1212103\n1999999\n') == '5\n'
    assert solve('1 3\n1000000000\n') == '0\n'
    assert solve('1 9\n1000000000\n') == '0\n'
    assert solve('1 0\n1\n') == '0\n'
    assert solve('1 1\n1\n') == '0\n'
    assert solve('1 3\n1\n') == '0\n'
    assert solve('1 9\n1\n') == '0\n'
    assert solve('2 8\n123456780\n123\n') == '1\n'
    assert solve('2 8\n12345678\n1230\n') == '0\n'
    assert solve('6 1\n10\n102\n120\n1032\n1212103\n1999999\n') == '5\n'
    assert solve('6 2\n10\n102\n120\n1032\n1212103\n1999999\n') == '4\n'
    assert solve('6 3\n10\n102\n120\n1032\n1212103\n1999999\n') == '2\n'
    assert solve('6 9\n10\n102\n120\n1032\n1212103\n1999999\n') == '0\n'
    assert solve('1 2\n2220\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
