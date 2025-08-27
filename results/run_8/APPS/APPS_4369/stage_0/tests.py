import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '3\n'
    assert solve('2\n') == '1\n'
    assert solve('100\n') == '50\n'
    assert solve('1\n') == '1\n'
    assert solve('3\n') == '2\n'
    assert solve('4\n') == '2\n'
    assert solve('50\n') == '25\n'
    assert solve('97\n') == '49\n'
    assert solve('99\n') == '50\n'
    assert solve('42\n') == '21\n'
    print('OK')

if __name__ == '__main__':
    main()
