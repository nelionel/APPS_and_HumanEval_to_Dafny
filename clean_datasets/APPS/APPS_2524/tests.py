import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '6\n'
    assert solve('10\n3 1 4 1 5 9 2 6 5 3\n') == '237\n'
    assert solve('10\n3 14 159 2653 58979 323846 2643383 27950288 419716939 9375105820\n') == '103715602\n'
    print('OK')

if __name__ == '__main__':
    main()
