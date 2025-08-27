import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('105\n') == '1\n'
    assert solve('7\n') == '0\n'
    assert solve('104\n') == '0\n'
    assert solve('134\n') == '1\n'
    assert solve('135\n') == '2\n'
    assert solve('164\n') == '2\n'
    assert solve('165\n') == '3\n'
    assert solve('188\n') == '3\n'
    assert solve('189\n') == '4\n'
    assert solve('194\n') == '4\n'
    assert solve('195\n') == '5\n'
    assert solve('200\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
