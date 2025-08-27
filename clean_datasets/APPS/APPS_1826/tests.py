import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nRUURU\n') == '3\n'
    assert solve('17\nUUURRRRRUUURURUUU\n') == '13\n'
    assert solve('100\nUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU\n') == '100\n'
    assert solve('100\nRRURRUUUURURRRURRRRURRRRRRURRUURRRUUURUURURRURUURUURRUURUURRURURUUUUURUUUUUURRUUURRRURRURRRUURRUUUUR\n') == '67\n'
    assert solve('100\nUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUURUUUUUUUUUUUUUUUUUUUUU\n') == '99\n'
    assert solve('3\nRUR\n') == '2\n'
    assert solve('1\nR\n') == '1\n'
    assert solve('5\nRURUU\n') == '3\n'
    assert solve('1\nU\n') == '1\n'
    assert solve('2\nUR\n') == '1\n'
    assert solve('23\nUUUUUUUUUUUUUUUUUUUUUUU\n') == '23\n'
    print('OK')

if __name__ == '__main__':
    main()
