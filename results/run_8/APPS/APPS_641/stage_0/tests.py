import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 of week\n') == '52\n'
    assert solve('30 of month\n') == '11\n'
    assert solve('17 of month\n') == '12\n'
    assert solve('31 of month\n') == '7\n'
    assert solve('6 of week\n') == '53\n'
    assert solve('1 of week\n') == '52\n'
    assert solve('2 of week\n') == '52\n'
    assert solve('3 of week\n') == '52\n'
    assert solve('5 of week\n') == '53\n'
    assert solve('7 of week\n') == '52\n'
    assert solve('1 of month\n') == '12\n'
    assert solve('2 of month\n') == '12\n'
    assert solve('3 of month\n') == '12\n'
    assert solve('4 of month\n') == '12\n'
    assert solve('5 of month\n') == '12\n'
    assert solve('6 of month\n') == '12\n'
    assert solve('7 of month\n') == '12\n'
    assert solve('8 of month\n') == '12\n'
    assert solve('9 of month\n') == '12\n'
    assert solve('10 of month\n') == '12\n'
    print('OK')

if __name__ == '__main__':
    main()
