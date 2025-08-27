import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 3 2 3\n') == 'First\n'
    assert solve('2\n2 2\n') == 'Second\n'
    assert solve('4\n2 4 6 8\n') == 'Second\n'
    assert solve('5\n1 1 1 1 1\n') == 'First\n'
    assert solve('4\n720074544 345031254 849487632 80870826\n') == 'Second\n'
    assert solve('1\n0\n') == 'Second\n'
    assert solve('1\n999999999\n') == 'First\n'
    assert solve('2\n1 999999999\n') == 'First\n'
    assert solve('4\n3 3 4 4\n') == 'First\n'
    assert solve('2\n1 2\n') == 'First\n'
    assert solve('8\n2 2 2 1 1 2 2 2\n') == 'First\n'
    assert solve('5\n3 3 2 2 2\n') == 'First\n'
    assert solve('4\n0 1 1 0\n') == 'First\n'
    assert solve('3\n1 2 2\n') == 'First\n'
    assert solve('6\n2 2 1 1 4 2\n') == 'First\n'
    assert solve('8\n2 2 2 3 3 2 2 2\n') == 'First\n'
    assert solve('4\n2 3 3 4\n') == 'First\n'
    assert solve('10\n2 2 2 2 3 1 2 2 2 2\n') == 'First\n'
    assert solve('6\n2 2 1 1 2 2\n') == 'First\n'
    assert solve('3\n1 1 2\n') == 'First\n'
    print('OK')

if __name__ == '__main__':
    main()
