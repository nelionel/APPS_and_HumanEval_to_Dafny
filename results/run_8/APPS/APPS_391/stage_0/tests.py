import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '-1\n'
    assert solve('2\n') == 'bb\nww\n\nbb\nww\n'
    assert solve('3\n') == '-1\n'
    assert solve('4\n') == 'bbbb\nbwwb\nbwwb\nbbbb\n\nwwww\nwbbw\nwbbw\nwwww\n\nbbbb\nbwwb\nbwwb\nbbbb\n\nwwww\nwbbw\nwbbw\nwwww\n'
    assert solve('5\n') == '-1\n'
    assert solve('6\n') == 'bbbbbb\nbwwwwb\nbwbbwb\nbwbbwb\nbwwwwb\nbbbbbb\n\nwwwwww\nwbbbbw\nwbwwbw\nwbwwbw\nwbbbbw\nwwwwww\n\nbbbbbb\nbwwwwb\nbwbbwb\nbwbbwb\nbwwwwb\nbbbbbb\n\nwwwwww\nwbbbbw\nwbwwbw\nwbwwbw\nwbbbbw\nwwwwww\n\nbbbbbb\nbwwwwb\nbwbbwb\nbwbbwb\nbwwwwb\nbbbbbb\n\nwwwwww\nwbbbbw\nwbwwbw\nwbwwbw\nwbbbbw\nwwwwww\n'
    assert solve('7\n') == '-1\n'
    assert solve('9\n') == '-1\n'
    assert solve('11\n') == '-1\n'
    assert solve('13\n') == '-1\n'
    assert solve('15\n') == '-1\n'
    assert solve('17\n') == '-1\n'
    assert solve('19\n') == '-1\n'
    assert solve('21\n') == '-1\n'
    assert solve('23\n') == '-1\n'
    assert solve('25\n') == '-1\n'
    assert solve('27\n') == '-1\n'
    assert solve('29\n') == '-1\n'
    assert solve('31\n') == '-1\n'
    assert solve('33\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
