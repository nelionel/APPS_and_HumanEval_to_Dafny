import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 1\n1 2\n1 3\n') == '6\n'
    assert solve('3 3\n1 1\n1 1\n1 3\n') == '2\n'
    assert solve('4 10\n5 3\n2 1\n3 2\n5 1\n') == '10\n'
    assert solve('1 1\n1 1\n') == '1\n'
    assert solve('1 1\n1 3\n') == '1\n'
    assert solve('1 2\n1 2\n') == '0\n'
    assert solve('1 15\n15 1\n') == '1\n'
    assert solve('1 225\n15 1\n') == '0\n'
    assert solve('2 1\n1 2\n1 2\n') == '2\n'
    assert solve('2 1\n1 1\n1 1\n') == '2\n'
    assert solve('2 1\n3 1\n2 2\n') == '0\n'
    assert solve('2 2\n1 3\n1 3\n') == '0\n'
    assert solve('2 2\n1 3\n1 1\n') == '2\n'
    assert solve('2 2\n2 3\n3 3\n') == '1\n'
    assert solve('2 3\n1 1\n1 1\n') == '0\n'
    assert solve('2 3\n2 2\n2 3\n') == '0\n'
    assert solve('2 3\n2 3\n2 1\n') == '0\n'
    assert solve('2 4\n1 3\n1 2\n') == '0\n'
    assert solve('15 15\n1 1\n1 1\n1 1\n1 1\n1 1\n1 2\n1 2\n1 2\n1 2\n1 2\n1 3\n1 3\n1 3\n1 3\n1 3\n') == '420863916\n'
    assert solve('2 4\n1 1\n2 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
