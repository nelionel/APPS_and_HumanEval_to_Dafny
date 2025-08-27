import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\naz\nbf\n') == 'bc\n'
    assert solve('5\nafogk\nasdji\n') == 'alvuw\n'
    assert solve('6\nnijfvj\ntvqhwp\n') == 'qoztvz\n'
    assert solve('1\nh\nz\n') == 'q\n'
    assert solve('5\njzokb\nxiahb\n') == 'qquio\n'
    assert solve('12\nlylfekzszgqx\noewrpuflwlir\n') == 'nbqykcppkvzu\n'
    assert solve('1\na\nc\n') == 'b\n'
    assert solve('3\nccb\nccd\n') == 'ccc\n'
    assert solve('10\nzzzzzzzzzx\nzzzzzzzzzz\n') == 'zzzzzzzzzy\n'
    assert solve('1\nb\nd\n') == 'c\n'
    print('OK')

if __name__ == '__main__':
    main()
