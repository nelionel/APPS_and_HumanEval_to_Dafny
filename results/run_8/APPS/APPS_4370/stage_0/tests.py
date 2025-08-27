import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n') == 'Yay!\n'
    assert solve('8 8\n') == 'Yay!\n'
    assert solve('11 4\n') == ':(\n'
    assert solve('1 1\n') == 'Yay!\n'
    assert solve('15 1\n') == ':(\n'
    assert solve('1 15\n') == ':(\n'
    assert solve('4 9\n') == ':(\n'
    assert solve('6 7\n') == 'Yay!\n'
    assert solve('2 3\n') == 'Yay!\n'
    assert solve('9 1\n') == ':(\n'
    print('OK')

if __name__ == '__main__':
    main()
