import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 8\n') == '>\n'
    assert solve('10 3\n') == '<\n'
    assert solve('6 6\n') == '=\n'
    assert solve('14 1\n') == '>\n'
    assert solve('2 4\n') == '=\n'
    assert solve('987654321 123456987\n') == '<\n'
    assert solve('1 10\n') == '<\n'
    assert solve('9 1\n') == '>\n'
    assert solve('1 1\n') == '=\n'
    assert solve('2 2\n') == '=\n'
    assert solve('3 3\n') == '=\n'
    assert solve('4 4\n') == '=\n'
    assert solve('5 5\n') == '=\n'
    assert solve('2 3\n') == '<\n'
    assert solve('2 5\n') == '>\n'
    assert solve('3 2\n') == '>\n'
    assert solve('3 4\n') == '>\n'
    assert solve('3 5\n') == '>\n'
    assert solve('4 2\n') == '=\n'
    assert solve('4 3\n') == '<\n'
    print('OK')

if __name__ == '__main__':
    main()
