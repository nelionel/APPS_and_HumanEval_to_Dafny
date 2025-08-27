import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nabacaba\nzyxaabcaabkjh\nonetwothree\nthreetwoone\none\nzzonneyy\none\nnone\ntwenty\nten\n') == 'YES\nYES\nNO\nYES\nNO\n'
    assert solve('2\nabacaba\nzyxaabcaabkjh\nonetwothree\nthreetwoone\n') == 'YES\nYES\n'
    assert solve('1\na\nabcd\n') == 'YES\n'
    assert solve('1\ndaaaaaaaa\nbbbbbbbbb\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
