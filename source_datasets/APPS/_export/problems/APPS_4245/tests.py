import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 10\n') == '3\n'
    assert solve('8 9\n') == '2\n'
    assert solve('8 8\n') == '1\n'
    assert solve('4 12\n') == '4\n'
    assert solve('9 12\n') == '2\n'
    assert solve('13 17\n') == '2\n'
    assert solve('3 17\n') == '8\n'
    assert solve('10 19\n') == '2\n'
    assert solve('6 11\n') == '2\n'
    assert solve('20 19\n') == '1\n'
    assert solve('10 6\n') == '1\n'
    assert solve('2 20\n') == '19\n'
    assert solve('2 1\n') == '0\n'
    assert solve('20 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
