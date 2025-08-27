import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n010011\n0\n1111000\n') == '2\n0\n0\n'
    assert solve('7\n0\n0\n0\n0\n0\n0\n0\n') == '0\n0\n0\n0\n0\n0\n0\n'
    assert solve('2\n01010\n0\n') == '1\n0\n'
    assert solve('1\n01111110\n') == '0\n'
    assert solve('1\n00101111100\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
