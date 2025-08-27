import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 15\n') == '2 1 3\n'
    assert solve('4 67\n') == '2 1 3\n'
    assert solve('4 68\n') == '2 1 4\n'
    assert solve('3 1\n') == '2 1 3\n'
    assert solve('3 180\n') == '2 1 3\n'
    assert solve('100000 1\n') == '2 1 558\n'
    assert solve('100000 180\n') == '2 1 100000\n'
    assert solve('100000 42\n') == '2 1 23335\n'
    assert solve('100000 123\n') == '2 1 68335\n'
    assert solve('5 1\n') == '2 1 3\n'
    assert solve('5 36\n') == '2 1 3\n'
    assert solve('5 54\n') == '2 1 3\n'
    assert solve('5 55\n') == '2 1 4\n'
    assert solve('5 70\n') == '2 1 4\n'
    assert solve('5 89\n') == '2 1 4\n'
    assert solve('5 90\n') == '2 1 4\n'
    assert solve('5 91\n') == '2 1 5\n'
    assert solve('5 111\n') == '2 1 5\n'
    assert solve('5 126\n') == '2 1 5\n'
    assert solve('5 127\n') == '2 1 5\n'
    print('OK')

if __name__ == '__main__':
    main()
