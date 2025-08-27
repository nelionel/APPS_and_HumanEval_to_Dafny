import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 20 30\n') == '60\n'
    assert solve('1 1 5\n') == '4\n'
    assert solve('100 33 34\n') == '134\n'
    assert solve('777 777 777\n') == '2331\n'
    assert solve('2 2 8\n') == '8\n'
    assert solve('12 34 56\n') == '92\n'
    assert solve('789 101112 131415\n') == '203802\n'
    assert solve('27485716 99999999 35182\n') == '55041796\n'
    assert solve('1 293548 5\n') == '12\n'
    assert solve('12059 259855 5874875\n') == '543828\n'
    assert solve('46981 105809 585858\n') == '305580\n'
    assert solve('9889 1221 2442\n') == '7326\n'
    assert solve('100500 200600 300700\n') == '601800\n'
    assert solve('318476 318476 318476\n') == '955428\n'
    assert solve('23985 3353 75633\n') == '54676\n'
    assert solve('120 1298 2222\n') == '2836\n'
    assert solve('98437 23487 666672\n') == '243848\n'
    assert solve('100000000 100000000 100000000\n') == '300000000\n'
    assert solve('2 5 2\n') == '8\n'
    assert solve('1 1000 1\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
