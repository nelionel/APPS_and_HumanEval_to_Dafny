import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 1\n') == '6\n'
    assert solve('6 4 2\n') == '8\n'
    assert solve('2 3 4\n') == '-1\n'
    assert solve('10 10 2\n') == '30\n'
    assert solve('1000000000 1000000000 2000000000\n') == '-1\n'
    assert solve('1000000000 1000000000 999999999\n') == '1000000000\n'
    assert solve('1000000000 1000000000 1\n') == '500000000000000000\n'
    assert solve('98283 999283848 23\n') == '4092192268041\n'
    assert solve('6 4 5\n') == '4\n'
    assert solve('6 4 6\n') == '2\n'
    assert solve('482738478 493948384 502919283\n') == '53\n'
    assert solve('1 1 1\n') == '-1\n'
    assert solve('1 1 2\n') == '-1\n'
    assert solve('1 1 1000000000\n') == '-1\n'
    assert solve('1000000000 1000000000 123456\n') == '8099000000000\n'
    assert solve('192837483 829387483 828374\n') == '193030320483\n'
    assert solve('987283748 999283748 589766888\n') == '999283748\n'
    assert solve('999999123 999999789 123456789\n') == '7999998312\n'
    assert solve('999999789 999999123 52452444\n') == '18999995991\n'
    assert solve('789789789 777888999 999999999\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
