import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('14\n') == '4 4\n'
    assert solve('2\n') == '0 2\n'
    assert solve('1\n') == '0 1\n'
    assert solve('3\n') == '0 2\n'
    assert solve('4\n') == '0 2\n'
    assert solve('5\n') == '0 2\n'
    assert solve('6\n') == '1 2\n'
    assert solve('7\n') == '2 2\n'
    assert solve('8\n') == '2 3\n'
    assert solve('9\n') == '2 4\n'
    assert solve('10\n') == '2 4\n'
    assert solve('11\n') == '2 4\n'
    assert solve('12\n') == '2 4\n'
    assert solve('13\n') == '3 4\n'
    assert solve('1000000\n') == '285714 285715\n'
    assert solve('16\n') == '4 6\n'
    assert solve('17\n') == '4 6\n'
    assert solve('18\n') == '4 6\n'
    assert solve('19\n') == '4 6\n'
    assert solve('20\n') == '5 6\n'
    print('OK')

if __name__ == '__main__':
    main()
