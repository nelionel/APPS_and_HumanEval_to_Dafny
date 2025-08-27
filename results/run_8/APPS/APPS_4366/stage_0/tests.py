import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 12\n') == '21\n'
    assert solve('19 0\n') == '19\n'
    assert solve('23 2\n') == '1\n'
    assert solve('22 1\n') == '23\n'
    assert solve('3 12\n') == '15\n'
    assert solve('6 20\n') == '2\n'
    assert solve('0 0\n') == '0\n'
    assert solve('16 8\n') == '0\n'
    assert solve('0 15\n') == '15\n'
    assert solve('23 23\n') == '22\n'
    print('OK')

if __name__ == '__main__':
    main()
