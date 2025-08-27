import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n') == '16\n'
    assert solve('3 7\n') == '0\n'
    assert solve('1337 42\n') == '95147305\n'
    assert solve('1 1\n') == '1\n'
    assert solve('500000 1\n') == '500000\n'
    assert solve('500000 500000\n') == '1\n'
    assert solve('500000 250000\n') == '803991687\n'
    assert solve('250000 500000\n') == '0\n'
    assert solve('500 100\n') == '337564072\n'
    assert solve('37 13\n') == '253439535\n'
    assert solve('1 500000\n') == '0\n'
    assert solve('500000 500\n') == '882447093\n'
    assert solve('500000 200\n') == '123055441\n'
    assert solve('123456 78901\n') == '963821949\n'
    assert solve('500000 50\n') == '635965713\n'
    print('OK')

if __name__ == '__main__':
    main()
