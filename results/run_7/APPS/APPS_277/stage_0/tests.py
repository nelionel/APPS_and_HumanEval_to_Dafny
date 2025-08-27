import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1 2\n') == '1\n'
    assert solve('8 2 6\n') == 'Final!\n'
    assert solve('8 7 5\n') == '2\n'
    assert solve('128 30 98\n') == 'Final!\n'
    assert solve('256 128 256\n') == 'Final!\n'
    assert solve('256 2 127\n') == '7\n'
    assert solve('2 1 2\n') == 'Final!\n'
    assert solve('2 2 1\n') == 'Final!\n'
    assert solve('4 1 3\n') == 'Final!\n'
    assert solve('4 1 4\n') == 'Final!\n'
    assert solve('4 2 1\n') == '1\n'
    assert solve('4 2 3\n') == 'Final!\n'
    assert solve('4 2 4\n') == 'Final!\n'
    assert solve('4 3 1\n') == 'Final!\n'
    assert solve('4 3 2\n') == 'Final!\n'
    assert solve('4 3 4\n') == '1\n'
    assert solve('4 4 1\n') == 'Final!\n'
    assert solve('4 4 2\n') == 'Final!\n'
    assert solve('4 4 3\n') == '1\n'
    assert solve('8 8 7\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
