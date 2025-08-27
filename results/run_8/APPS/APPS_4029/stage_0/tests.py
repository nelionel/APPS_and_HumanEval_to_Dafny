import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5071\n') == '4\n'
    assert solve('705\n') == '1\n'
    assert solve('1241367\n') == '-1\n'
    assert solve('7501\n') == '2\n'
    assert solve('507\n') == '2\n'
    assert solve('17010\n') == '1\n'
    assert solve('52231\n') == '6\n'
    assert solve('50267\n') == '5\n'
    assert solve('574196831896431419\n') == '33\n'
    assert solve('1\n') == '-1\n'
    assert solve('10\n') == '-1\n'
    assert solve('123456123450\n') == '0\n'
    assert solve('1000000000000000000\n') == '0\n'
    assert solve('100000000000762582\n') == '2\n'
    assert solve('123456789987654321\n') == '5\n'
    assert solve('213716413141380147\n') == '-1\n'
    assert solve('5284691\n') == '11\n'
    assert solve('750000000000000001\n') == '2\n'
    assert solve('101\n') == '-1\n'
    assert solve('275257725752725722\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
