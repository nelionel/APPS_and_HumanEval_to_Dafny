import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '6'
    assert solve('1\n') == '2'
    assert solve('3\n') == '14'
    assert solve('5\n') == '62'
    assert solve('12\n') == '8190'
    assert solve('34\n') == '34359738366'
    assert solve('43\n') == '17592186044414'
    assert solve('49\n') == '1125899906842622'
    assert solve('54\n') == '36028797018963966'
    assert solve('55\n') == '72057594037927934'
    print('OK')

if __name__ == '__main__':
    main()
