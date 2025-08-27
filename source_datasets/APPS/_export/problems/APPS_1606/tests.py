import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1 1\n0 1 1\n1 0 0\n12\n3\n2 3\n3\n2 2\n2 2\n1 3\n3\n3\n1 2\n2 1\n1 1\n3\n') == '01001\n'
    assert solve('1\n1\n9\n1 1\n3\n1 1\n1 1\n3\n1 1\n3\n1 1\n3\n') == '0010\n'
    assert solve('3\n0 0 0\n0 0 1\n0 1 1\n3\n1 2\n1 3\n1 1\n') == '\n'
    assert solve('3\n1 0 1\n0 1 1\n1 0 1\n4\n3\n3\n3\n3\n') == '1111\n'
    assert solve('1\n0\n5\n1 1\n3\n1 1\n1 1\n3\n') == '11\n'
    assert solve('2\n0 0\n0 0\n9\n3\n1 2\n2 2\n1 1\n2 1\n3\n1 2\n1 1\n3\n') == '000\n'
    assert solve('2\n0 1\n1 0\n7\n3\n3\n2 2\n3\n2 2\n2 1\n3\n') == '0011\n'
    assert solve('5\n1 0 1 0 1\n0 1 0 1 0\n1 0 1 0 1\n0 1 0 1 0\n1 0 1 0 1\n7\n3\n2 4\n1 3\n3\n2 5\n1 5\n3\n') == '111\n'
    assert solve('2\n1 0\n1 0\n4\n1 2\n3\n1 2\n3\n') == '01\n'
    assert solve('4\n1 1 0 0\n1 1 0 0\n0 0 0 0\n0 0 0 0\n2\n1 1\n3\n') == '1\n'
    assert solve('2\n1 1\n1 0\n5\n3\n1 1\n3\n2 1\n3\n') == '101\n'
    assert solve('2\n1 0\n1 1\n6\n1 2\n3\n2 1\n3\n1 1\n3\n') == '101\n'
    assert solve('2\n0 0\n0 0\n2\n1 1\n3\n') == '1\n'
    assert solve('2\n1 0\n0 1\n1\n3\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
