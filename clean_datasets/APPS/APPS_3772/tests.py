import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '1\n'
    assert solve('3 2\n') == '3\n'
    assert solve('199 200\n') == '200\n'
    assert solve('1 1000000000000000000\n') == '1000000000000000000\n'
    assert solve('3 1\n') == '3\n'
    assert solve('21 8\n') == '7\n'
    assert solve('18 55\n') == '21\n'
    assert solve('1 2\n') == '2\n'
    assert solve('2 1\n') == '2\n'
    assert solve('1 3\n') == '3\n'
    assert solve('2 3\n') == '3\n'
    assert solve('1 4\n') == '4\n'
    assert solve('5 2\n') == '4\n'
    assert solve('2 5\n') == '4\n'
    assert solve('4 5\n') == '5\n'
    assert solve('3 5\n') == '4\n'
    assert solve('13 4\n') == '7\n'
    assert solve('21 17\n') == '9\n'
    assert solve('5 8\n') == '5\n'
    assert solve('13 21\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
