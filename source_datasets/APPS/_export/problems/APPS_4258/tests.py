import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5 7\n') == '10\n'
    assert solve('3 2 9\n') == '6\n'
    assert solve('20 20 19\n') == '0\n'
    assert solve('7 10 12\n') == '10\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('14 3 19\n') == '3\n'
    assert solve('8 16 20\n') == '32\n'
    assert solve('4 13 17\n') == '52\n'
    assert solve('7 19 20\n') == '38\n'
    assert solve('6 3 18\n') == '9\n'
    assert solve('20 4 1\n') == '0\n'
    assert solve('2 4 1\n') == '0\n'
    assert solve('1 20 20\n') == '400\n'
    print('OK')

if __name__ == '__main__':
    main()
