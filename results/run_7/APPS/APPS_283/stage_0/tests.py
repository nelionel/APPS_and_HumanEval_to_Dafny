import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '1'
    assert solve('4\n') == '2'
    assert solve('10\n') == '2'
    assert solve('153\n') == '1'
    assert solve('1000\n') == '1'
    assert solve('1\n') == '3'
    assert solve('2\n') == '4'
    assert solve('5\n') == '1'
    assert solve('6\n') == '4'
    assert solve('7\n') == '1'
    assert solve('8\n') == '1'
    assert solve('9\n') == '1'
    assert solve('11\n') == '1'
    assert solve('998\n') == '1'
    assert solve('996\n') == '3'
    assert solve('36\n') == '4'
    assert solve('210\n') == '4'
    assert solve('270\n') == '4'
    assert solve('306\n') == '4'
    assert solve('330\n') == '5'
    print('OK')

if __name__ == '__main__':
    main()
