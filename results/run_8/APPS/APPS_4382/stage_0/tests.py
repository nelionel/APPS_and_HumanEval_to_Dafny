import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '8\n'
    assert solve('1\n') == '1\n'
    assert solve('3\n') == '27\n'
    assert solve('4\n') == '64\n'
    assert solve('5\n') == '125\n'
    assert solve('6\n') == '216\n'
    assert solve('7\n') == '343\n'
    assert solve('8\n') == '512\n'
    assert solve('9\n') == '729\n'
    print('OK')

if __name__ == '__main__':
    main()
