import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n>= 1 Y\n< 3 N\n<= -3 N\n> 55 N\n') == '17\n'
    assert solve('2\n> 100 Y\n< -100 Y\n') == 'Impossible\n'
    assert solve('4\n< 1 N\n> 1 N\n> 1 N\n> 1 N\n') == '1\n'
    assert solve('4\n<= 1 Y\n>= 1 Y\n>= 1 Y\n<= 1 Y\n') == '1\n'
    assert solve('4\n< 10 Y\n> -6 Y\n< 10 Y\n< -10 N\n') == '-5\n'
    assert solve('1\n< 1 N\n') == '1361956\n'
    assert solve('1\n<= 1 Y\n') == '-1998638045\n'
    assert solve('1\n> 1 N\n') == '-1998638045\n'
    assert solve('1\n>= 1 Y\n') == '1361956\n'
    assert solve('4\n< 1 N\n< 1 N\n< 1 N\n<= 1 Y\n') == '1\n'
    assert solve('4\n< 1 N\n>= 1 Y\n< 1 N\n< 1 N\n') == '1361956\n'
    assert solve('4\n> 1 N\n<= 1 Y\n<= 1 Y\n> 1 N\n') == '-1998638045\n'
    assert solve('4\n>= 1 Y\n> 1 N\n>= 1 Y\n>= 1 Y\n') == '1\n'
    assert solve('4\n<= 9 Y\n< 3 Y\n< 2 Y\n< 2 Y\n') == '-1998638045\n'
    assert solve('4\n< 0 N\n< -7 N\n>= 8 N\n>= -5 Y\n') == '3\n'
    assert solve('4\n<= -6 N\n<= -8 N\n<= 3 Y\n<= 7 Y\n') == '-2\n'
    assert solve('4\n>= 7 N\n<= -1 N\n>= 5 N\n<= -10 N\n') == '0\n'
    assert solve('4\n> 5 N\n>= -5 Y\n> -9 Y\n> -9 Y\n') == '-4\n'
    assert solve('10\n<= -60 N\n>= -59 Y\n> 22 Y\n> 95 N\n<= 91 Y\n> 77 Y\n>= -59 Y\n> -25 Y\n> -22 Y\n>= 52 Y\n') == '85\n'
    assert solve('10\n>= -18 Y\n>= -35 Y\n> -94 Y\n< -23 N\n< -69 N\n< -68 N\n< 82 Y\n> 92 N\n< 29 Y\n>= -25 Y\n') == '18\n'
    print('OK')

if __name__ == '__main__':
    main()
