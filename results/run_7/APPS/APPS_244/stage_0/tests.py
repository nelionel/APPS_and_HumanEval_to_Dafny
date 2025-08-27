import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2\n') == '1\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('2\n2\n') == '0\n'
    assert solve('3\n1\n') == '1\n'
    assert solve('3\n2\n') == '0\n'
    assert solve('3\n0\n') == '2\n'
    assert solve('2000000000\n0\n') == '1\n'
    assert solve('2\n0\n') == '1\n'
    assert solve('2\n1\n') == '2\n'
    assert solve('4\n0\n') == '2\n'
    assert solve('4\n1\n') == '0\n'
    assert solve('5\n0\n') == '0\n'
    assert solve('5\n1\n') == '2\n'
    assert solve('5\n2\n') == '1\n'
    assert solve('6\n0\n') == '0\n'
    assert solve('6\n1\n') == '1\n'
    assert solve('6\n2\n') == '2\n'
    assert solve('7\n0\n') == '1\n'
    assert solve('7\n1\n') == '0\n'
    assert solve('7\n2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
