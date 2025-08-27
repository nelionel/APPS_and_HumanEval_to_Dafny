import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '5\n'
    assert solve('3 2\n') == '3\n'
    assert solve('1000000000000000000 2\n') == '680057396\n'
    assert solve('1000000000000000000 3\n') == '615472476\n'
    assert solve('1000000000000000000 5\n') == '285726867\n'
    assert solve('1000000000000000000 42\n') == '683499162\n'
    assert solve('1000000000000000000 69\n') == '864131130\n'
    assert solve('1000000000000000000 99\n') == '847914677\n'
    assert solve('1000000000000000000 100\n') == '161502719\n'
    assert solve('1 2\n') == '1\n'
    assert solve('1 3\n') == '1\n'
    assert solve('1 4\n') == '1\n'
    assert solve('1 5\n') == '1\n'
    assert solve('2 2\n') == '2\n'
    assert solve('2 3\n') == '1\n'
    assert solve('2 4\n') == '1\n'
    assert solve('2 5\n') == '1\n'
    assert solve('5 2\n') == '8\n'
    assert solve('5 3\n') == '4\n'
    assert solve('5 4\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
