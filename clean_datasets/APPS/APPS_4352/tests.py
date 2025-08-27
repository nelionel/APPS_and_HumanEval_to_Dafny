import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 6\n') == 'Alice\n'
    assert solve('1 1\n') == 'Draw\n'
    assert solve('13 1\n') == 'Bob\n'
    assert solve('9 7\n') == 'Alice\n'
    assert solve('3 7\n') == 'Bob\n'
    assert solve('1 13\n') == 'Alice\n'
    assert solve('11 11\n') == 'Draw\n'
    assert solve('8 13\n') == 'Bob\n'
    assert solve('3 2\n') == 'Alice\n'
    assert solve('8 12\n') == 'Bob\n'
    print('OK')

if __name__ == '__main__':
    main()
