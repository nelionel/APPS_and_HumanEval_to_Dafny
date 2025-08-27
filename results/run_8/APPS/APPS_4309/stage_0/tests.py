import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('111\n') == '111\n'
    assert solve('112\n') == '222\n'
    assert solve('750\n') == '777\n'
    assert solve('234\n') == '333\n'
    assert solve('999\n') == '999\n'
    assert solve('626\n') == '666\n'
    assert solve('555\n') == '555\n'
    assert solve('554\n') == '555\n'
    assert solve('556\n') == '666\n'
    assert solve('680\n') == '777\n'
    assert solve('100\n') == '111\n'
    assert solve('998\n') == '999\n'
    print('OK')

if __name__ == '__main__':
    main()
