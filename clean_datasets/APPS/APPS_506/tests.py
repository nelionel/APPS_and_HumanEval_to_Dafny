import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n') == '2\n'
    assert solve('10 7\n') == '6\n'
    assert solve('1000000000000 1\n') == '1000000000000\n'
    assert solve('3 1\n') == '3\n'
    assert solve('4 1\n') == '4\n'
    assert solve('3 2\n') == '3\n'
    assert solve('4 2\n') == '2\n'
    assert solve('1000 700\n') == '6\n'
    assert solve('959986566087 524054155168\n') == '90\n'
    assert solve('4 3\n') == '4\n'
    assert solve('7 6\n') == '7\n'
    assert solve('1000 999\n') == '1000\n'
    assert solve('1000 998\n') == '500\n'
    assert solve('1000 997\n') == '336\n'
    assert solve('42 1\n') == '42\n'
    assert solve('1000 1\n') == '1000\n'
    assert solve('8 5\n') == '5\n'
    assert solve('13 8\n') == '6\n'
    assert solve('987 610\n') == '15\n'
    assert solve('442 42\n') == '22\n'
    print('OK')

if __name__ == '__main__':
    main()
