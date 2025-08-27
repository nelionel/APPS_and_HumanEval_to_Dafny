import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '2 1 \n'
    assert solve('3 2\n') == '1 3 2 \n'
    assert solve('1 1\n') == '1 \n'
    assert solve('3 1\n') == '1 2 3 \n'
    assert solve('3 3\n') == '2 3 1 \n'
    assert solve('3 4\n') == '3 2 1 \n'
    assert solve('4 1\n') == '1 2 3 4 \n'
    assert solve('4 3\n') == '1 3 4 2 \n'
    assert solve('4 4\n') == '1 4 3 2 \n'
    assert solve('4 8\n') == '4 3 2 1 \n'
    assert solve('5 2\n') == '1 2 3 5 4 \n'
    assert solve('5 7\n') == '1 4 5 3 2 \n'
    assert solve('5 15\n') == '4 5 3 2 1 \n'
    assert solve('6 23\n') == '2 5 6 4 3 1 \n'
    assert solve('7 7\n') == '1 2 3 6 7 5 4 \n'
    assert solve('7 44\n') == '2 4 7 6 5 3 1 \n'
    assert solve('8 1\n') == '1 2 3 4 5 6 7 8 \n'
    assert solve('8 127\n') == '7 8 6 5 4 3 2 1 \n'
    assert solve('8 128\n') == '8 7 6 5 4 3 2 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
