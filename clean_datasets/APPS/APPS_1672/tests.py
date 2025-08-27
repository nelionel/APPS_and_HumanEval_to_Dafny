import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n10\n10\n10\n01\n10\n10\n') == '3\n'
    assert solve('4\n01\n01\n10\n10\n') == '2\n'
    assert solve('1\n10\n') == '1\n'
    assert solve('2\n01\n10\n') == '2\n'
    assert solve('2\n10\n10\n') == '1\n'
    assert solve('3\n10\n01\n10\n') == '3\n'
    assert solve('1\n01\n') == '1\n'
    assert solve('2\n01\n01\n') == '1\n'
    assert solve('2\n10\n01\n') == '2\n'
    assert solve('3\n01\n01\n01\n') == '1\n'
    assert solve('3\n10\n10\n01\n') == '2\n'
    assert solve('3\n01\n10\n10\n') == '2\n'
    assert solve('115\n10\n10\n10\n10\n01\n01\n10\n10\n10\n01\n01\n10\n01\n01\n10\n10\n10\n01\n10\n01\n10\n10\n01\n01\n10\n10\n10\n10\n01\n10\n01\n01\n10\n10\n10\n10\n01\n10\n10\n10\n01\n10\n01\n10\n10\n10\n10\n01\n01\n01\n10\n10\n01\n01\n01\n10\n10\n01\n10\n01\n01\n01\n01\n10\n10\n01\n10\n01\n01\n01\n01\n01\n10\n01\n10\n10\n01\n01\n01\n10\n01\n01\n10\n10\n01\n01\n01\n01\n01\n10\n01\n10\n01\n10\n01\n01\n01\n10\n01\n10\n10\n01\n10\n10\n01\n01\n01\n10\n10\n10\n10\n10\n10\n10\n10\n') == '55\n'
    print('OK')

if __name__ == '__main__':
    main()
