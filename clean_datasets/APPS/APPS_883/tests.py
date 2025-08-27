import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n1\n') == '3\n'
    assert solve('1\n2\n') == '2\n'
    assert solve('2\n3 5\n') == '3\n'
    assert solve('2\n3 5\n') == '3\n'
    assert solve('1\n5\n') == '3\n'
    assert solve('5\n4 4 3 5 1\n') == '4\n'
    assert solve('6\n2 3 2 2 1 3\n') == '4\n'
    assert solve('8\n2 2 5 3 4 3 3 2\n') == '4\n'
    assert solve('7\n4 1 3 2 2 4 5\n') == '4\n'
    assert solve('3\n3 5 1\n') == '4\n'
    assert solve('95\n4 2 3 4 4 5 2 2 4 4 3 5 3 3 3 5 4 2 5 4 2 1 1 3 4 2 1 3 5 4 2 1 1 5 1 1 2 2 4 4 5 4 5 5 2 1 2 2 2 4 5 5 2 4 3 4 4 3 5 2 4 1 5 4 5 1 3 2 4 2 2 1 5 3 1 5 3 4 3 3 2 1 2 2 1 3 1 5 2 3 1 1 2 5 2\n') == '5\n'
    assert solve('31\n3 2 3 3 3 3 4 4 1 5 5 4 2 4 3 2 2 1 4 4 1 2 3 1 1 5 5 3 4 4 1\n') == '4\n'
    assert solve('42\n3 1 2 2 5 1 2 2 4 5 4 5 2 5 4 5 4 4 1 4 3 3 4 4 4 4 3 2 1 3 4 5 5 2 1 2 1 5 5 2 4 4\n') == '5\n'
    assert solve('25\n4 5 5 5 3 1 1 4 4 4 3 5 4 4 1 4 4 1 2 4 2 5 4 5 3\n') == '5\n'
    assert solve('73\n3 4 3 4 5 1 3 4 2 1 4 2 2 3 5 3 1 4 2 3 2 1 4 5 3 5 2 2 4 3 2 2 5 3 2 3 5 1 3 1 1 4 5 2 4 2 5 1 4 3 1 3 1 4 2 3 3 3 3 5 5 2 5 2 5 4 3 1 1 5 5 2 3\n') == '4\n'
    assert solve('46\n1 4 4 5 4 5 2 3 5 5 3 2 5 4 1 3 2 2 1 4 3 1 5 5 2 2 2 2 4 4 1 1 4 3 4 3 1 4 2 2 4 2 3 2 5 2\n') == '4\n'
    assert solve('23\n5 2 1 1 4 2 5 5 3 5 4 5 5 1 1 5 2 4 5 3 4 4 3\n') == '5\n'
    assert solve('6\n4 2 3 1 3 5\n') == '4\n'
    assert solve('15\n5 5 5 3 5 4 1 3 3 4 3 4 1 4 4\n') == '5\n'
    assert solve('93\n1 3 1 4 3 3 5 3 1 4 5 4 3 2 2 4 3 1 4 1 2 3 3 3 2 5 1 3 1 4 5 1 1 1 4 2 1 2 3 1 1 1 5 1 5 5 1 2 5 4 3 2 2 4 4 2 5 4 5 5 3 1 3 1 2 1 3 1 1 2 3 4 4 5 5 3 2 1 3 3 5 1 3 5 4 4 1 3 3 4 2 3 2\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
