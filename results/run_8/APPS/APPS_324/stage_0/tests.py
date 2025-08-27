import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '9 8\n'
    assert solve('512\n') == '4608 4096\n'
    assert solve('10000000\n') == '90000000 80000000\n'
    assert solve('2\n') == '18 16\n'
    assert solve('3\n') == '27 24\n'
    assert solve('4\n') == '36 32\n'
    assert solve('8958020\n') == '80622180 71664160\n'
    assert solve('6\n') == '54 48\n'
    assert solve('7\n') == '63 56\n'
    assert solve('8\n') == '72 64\n'
    assert solve('9\n') == '81 72\n'
    assert solve('10\n') == '90 80\n'
    assert solve('11\n') == '99 88\n'
    assert solve('12\n') == '108 96\n'
    assert solve('13\n') == '117 104\n'
    assert solve('14\n') == '126 112\n'
    assert solve('15\n') == '135 120\n'
    assert solve('16\n') == '144 128\n'
    assert solve('17\n') == '153 136\n'
    assert solve('18\n') == '162 144\n'
    print('OK')

if __name__ == '__main__':
    main()
