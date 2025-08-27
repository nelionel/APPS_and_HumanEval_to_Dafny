import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\n') == '101\n'
    assert solve('4 8\n') == '110110110101\n'
    assert solve('4 10\n') == '11011011011011\n'
    assert solve('1 5\n') == '-1\n'
    assert solve('3 4\n') == '1010101\n'
    assert solve('3 10\n') == '-1\n'
    assert solve('74 99\n') == '11011011011011011011011011011011011011011011011011011011011011011011011010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101\n'
    assert solve('19 30\n') == '1101101101101101101101101101101010101010101010101\n'
    assert solve('33 77\n') == '-1\n'
    assert solve('3342 3339\n') == '-1\n'
    assert solve('7757 7755\n') == '-1\n'
    assert solve('10 8\n') == '-1\n'
    assert solve('9801 19605\n') == '-1\n'
    assert solve('1781 1272\n') == '-1\n'
    assert solve('9079 100096\n') == '-1\n'
    assert solve('32342 64687\n') == '-1\n'
    assert solve('873192 873189\n') == '-1\n'
    assert solve('3 1\n') == '-1\n'
    assert solve('14124 242112\n') == '-1\n'
    assert solve('2 1\n') == '010'
    print('OK')

if __name__ == '__main__':
    main()
