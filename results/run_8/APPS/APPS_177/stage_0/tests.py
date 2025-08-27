import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n') == '7\n'
    assert solve('21\n') == '5\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('3\n') == '3\n'
    assert solve('4\n') == '4\n'
    assert solve('5\n') == '5\n'
    assert solve('6\n') == '6\n'
    assert solve('8\n') == '8\n'
    assert solve('9\n') == '9\n'
    assert solve('10\n') == '1\n'
    assert solve('12\n') == '1\n'
    assert solve('188\n') == '9\n'
    assert solve('189\n') == '9\n'
    assert solve('190\n') == '1\n'
    assert solve('191\n') == '0\n'
    assert solve('192\n') == '0\n'
    assert solve('193\n') == '1\n'
    assert solve('194\n') == '0\n'
    assert solve('195\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
