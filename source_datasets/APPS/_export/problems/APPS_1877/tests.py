import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\nU\n') == '0\n'
    assert solve('6\nRURUUR\n') == '1\n'
    assert solve('7\nURRRUUU\n') == '2\n'
    assert solve('100\nRUURUURRUURUUUUURRUUURRRRUURRURRURRRRUUUUUURRUURRRRURUUURUURURRRRRURUURRUURUURRUUURUUUUUURRUUUURUUUR\n') == '3\n'
    assert solve('7\nURURRUR\n') == '1\n'
    assert solve('15\nRUURRRRURRUUUUU\n') == '3\n'
    assert solve('6\nUURRRU\n') == '1\n'
    assert solve('7\nRRRRRRR\n') == '0\n'
    assert solve('2\nUR\n') == '0\n'
    assert solve('2\nUU\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
