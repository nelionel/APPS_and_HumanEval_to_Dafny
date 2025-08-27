import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4 4 4\n') == '2\n'
    assert solve('4\n5 4 5 5\n') == '0\n'
    assert solve('4\n5 3 3 5\n') == '1\n'
    assert solve('1\n5\n') == '0\n'
    assert solve('4\n3 2 5 4\n') == '2\n'
    assert solve('5\n5 4 3 2 5\n') == '2\n'
    assert solve('8\n5 4 2 5 5 2 5 5\n') == '1\n'
    assert solve('5\n5 5 2 5 5\n') == '1\n'
    assert solve('6\n5 5 5 5 5 2\n') == '0\n'
    assert solve('6\n2 2 2 2 2 2\n') == '5\n'
    assert solve('100\n3 2 4 3 3 3 4 2 3 5 5 2 5 2 3 2 4 4 4 5 5 4 2 5 4 3 2 5 3 4 3 4 2 4 5 4 2 4 3 4 5 2 5 3 3 4 2 2 4 4 4 5 4 3 3 3 2 5 2 2 2 3 5 4 3 2 4 5 5 5 2 2 4 2 3 3 3 5 3 2 2 4 5 5 4 5 5 4 2 3 2 2 2 2 5 3 5 2 3 4\n') == '40\n'
    assert solve('1\n2\n') == '1\n'
    assert solve('1\n3\n') == '1\n'
    assert solve('1\n4\n') == '1\n'
    assert solve('4\n3 2 5 5\n') == '1\n'
    assert solve('6\n4 3 3 3 3 4\n') == '4\n'
    assert solve('8\n3 3 5 3 3 3 5 5\n') == '3\n'
    assert solve('10\n2 4 5 5 5 5 2 3 3 2\n') == '3\n'
    assert solve('20\n5 2 5 2 2 2 2 2 5 2 2 5 2 5 5 2 2 5 2 2\n') == '10\n'
    assert solve('25\n4 4 4 4 3 4 3 3 3 3 3 4 4 3 4 4 4 4 4 3 3 3 4 3 4\n') == '13\n'
    print('OK')

if __name__ == '__main__':
    main()
