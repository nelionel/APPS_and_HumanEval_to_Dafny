import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('3\n') == '2 1\n'
    assert solve('8\n') == '4\n'
    assert solve('100000\n') == '17 16 11 10 8 6\n'
    assert solve('12345\n') == '14 13 6 5 4 1\n'
    assert solve('32\n') == '6\n'
    assert solve('70958\n') == '17 13 11 9 6 4 3 2\n'
    assert solve('97593\n') == '17 15 14 13 12 11 9 6 5 4 1\n'
    assert solve('91706\n') == '17 15 14 11 10 6 5 4 2\n'
    assert solve('85371\n') == '17 15 12 11 9 7 6 5 4 2 1\n'
    assert solve('97205\n') == '17 15 14 13 12 10 9 8 6 5 3 1\n'
    assert solve('34768\n') == '16 11 10 9 8 7 5\n'
    assert solve('12705\n') == '14 13 9 8 6 1\n'
    assert solve('30151\n') == '15 14 13 11 9 8 7 3 2 1\n'
    assert solve('4974\n') == '13 10 9 7 6 4 3 2\n'
    assert solve('32728\n') == '15 14 13 12 11 10 9 8 7 5 4\n'
    assert solve('8192\n') == '14\n'
    assert solve('65536\n') == '17\n'
    assert solve('32\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
