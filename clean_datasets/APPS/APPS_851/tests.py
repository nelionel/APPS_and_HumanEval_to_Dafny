import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n010\n') == '1\n'
    assert solve('8 3\n01010110\n') == '3\n'
    assert solve('9 5\n001100110\n') == '2\n'
    assert solve('2 2\n00\n') == '0\n'
    assert solve('3 2\n010\n') == '1\n'
    assert solve('3 2\n000\n') == '1\n'
    assert solve('3 3\n000\n') == '0\n'
    assert solve('4 2\n0000\n') == '2\n'
    assert solve('4 2\n0100\n') == '2\n'
    assert solve('4 2\n0010\n') == '2\n'
    assert solve('4 2\n0110\n') == '2\n'
    assert solve('4 3\n0000\n') == '1\n'
    assert solve('4 3\n0010\n') == '1\n'
    assert solve('4 3\n0100\n') == '1\n'
    assert solve('4 3\n0110\n') == '2\n'
    assert solve('4 4\n0000\n') == '0\n'
    assert solve('4 4\n0100\n') == '1\n'
    assert solve('4 4\n0010\n') == '1\n'
    assert solve('4 4\n0110\n') == '2\n'
    assert solve('10 3\n0111011010\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
