import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n') == '6\n'
    assert solve('4 4\n') == '5\n'
    assert solve('100 100\n') == '197\n'
    assert solve('1 100\n') == '98\n'
    assert solve('100 1\n') == '98\n'
    assert solve('1 4\n') == '2\n'
    assert solve('1 1\n') == '0\n'
    assert solve('8 8\n') == '13\n'
    assert solve('7 2\n') == '7\n'
    assert solve('24 15\n') == '36\n'
    assert solve('19 30\n') == '47\n'
    assert solve('15 31\n') == '44\n'
    assert solve('14 15\n') == '27\n'
    assert solve('58 33\n') == '89\n'
    assert solve('15 25\n') == '38\n'
    assert solve('59 45\n') == '102\n'
    assert solve('3 73\n') == '74\n'
    assert solve('48 1\n') == '47\n'
    assert solve('100 25\n') == '122\n'
    assert solve('40 49\n') == '86\n'
    print('OK')

if __name__ == '__main__':
    main()
