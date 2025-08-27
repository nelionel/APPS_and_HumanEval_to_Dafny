import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n') == '5\n'
    assert solve('7\n') == '18\n'
    assert solve('54\n') == '114\n'
    assert solve('1\n') == '4\n'
    assert solve('2\n') == '4\n'
    assert solve('3\n') == '9\n'
    assert solve('4\n') == '4\n'
    assert solve('100\n') == '27\n'
    assert solve('99\n') == '27\n'
    assert solve('97\n') == '120\n'
    assert solve('95\n') == '107\n'
    assert solve('27\n') == '113\n'
    print('OK')

if __name__ == '__main__':
    main()
