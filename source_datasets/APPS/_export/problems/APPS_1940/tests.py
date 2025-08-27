import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n2 3 4\n') == '3\n'
    assert solve('5 4\n3 1 8 9 7\n') == '5\n'
    assert solve('1 22\n1\n') == '1\n'
    assert solve('3 57\n78 165 54\n') == '3\n'
    assert solve('5 72\n74 10 146 189 184\n') == '6\n'
    assert solve('9 13\n132 87 200 62 168 51 185 192 118\n') == '48\n'
    assert solve('1 1\n10000\n') == '5000\n'
    assert solve('10 1\n1 1 1 1 1 1 1 1 1 1\n') == '5\n'
    assert solve('2 2\n2 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
