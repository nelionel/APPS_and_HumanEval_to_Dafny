import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('bwwwbwwbw\n') == '5\n'
    assert solve('bwwbwwb\n') == '3\n'
    assert solve('bwb\n') == '3\n'
    assert solve('bbbbwbwwbbwwwwwbbbwb\n') == '4\n'
    assert solve('bbwwwbwwbwwbbwwwwwbbbbbbwbwwwwbbwwbbwbbwbwwwbwwwwbwwbbwwwbbwbbwwbbwbwwwwwwwbbwwbbwwbbwwbbbwbwbbbwbbbwwwbbbwwwwbbwbwbbwwbwbbbwbwwbbwbbwbbwbwwwwbbbbbwwb\n') == '5\n'
    assert solve('wwwbbwbbbwbwbwwbwwbbbwbwbwwbbbwbwwwbwwbwbbbbwwbwwwwwbwwwwwwwwbbwwwwbbbbbwbwbbwwbbbbbwbwbbwbwwwbbwwbbbwwwbbwwbwwbbbbwwbwbbwbwwbbwbwbwbbwwbwwwbwbwbbbwwwwwwbwwbbbwwbwwbwbwwwbbwwwwwwwwwbwwbwbbbwbwwwwbwwbbwbbwbwwbwwbwwbbwbbwwwwbwwwbwwwbwbwwwbbwwbbwwbwbwwwwwwbwbwwwwbbwwwbwbwwwbbwwwwwbwwbwbbbbbwbwwbbbbbbbwbbwbbwwwwwbbbbbbwbbwwwwwwbwwwwbbbbwbwbbbbbbbbwwbbwwwwwwbbbbwbwbbwwbwwwbwbwbbbwwbbbbbwbbbbbbwbwwbwbbbwbbwbbwbwwwbwwwbwwwwbbwwbwwwwbbbwwbbbbwwwwwbwwwwwwbwbwwwwbwwwbwwwbwwbwbbwbbwbbwwbbbbbbbbwbwbbbwwwwwb\n') == '7\n'
    assert solve('bw\n') == '2\n'
    assert solve('b\n') == '1\n'
    assert solve('w\n') == '1\n'
    assert solve('bbbbbbwbwb\n') == '5\n'
    assert solve('wbwb\n') == '4\n'
    assert solve('bwbw\n') == '4\n'
    assert solve('wbwbwbwbwbwb\n') == '12\n'
    assert solve('wbwbwbwbwb\n') == '10\n'
    assert solve('bwbwbw\n') == '6\n'
    assert solve('bww\n') == '3\n'
    assert solve('wbwbwb\n') == '6\n'
    assert solve('www\n') == '1\n'
    assert solve('bwbwbwbwbwbw\n') == '12\n'
    assert solve('bwbwbwbwbwbwbwbwbwbwbwbwbwbwbwbwbwbwbwbwbw\n') == '42\n'
    print('OK')

if __name__ == '__main__':
    main()
