import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 2\nYYY\nNNN\nYNY\n') == '2\n'
    assert solve('4 4 1\nNNNY\nNNYN\nNYNN\nYNNN\n') == '4\n'
    assert solve('3 5 2\nNYNNY\nYNNNN\nNNYYN\n') == '0\n'
    assert solve('1 10 1\nYYYNYNNYNN\n') == '5\n'
    assert solve('10 1 5\nY\nN\nN\nN\nY\nN\nN\nY\nN\nN\n') == '0\n'
    assert solve('10 10 1\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\nNNNNNNNNNN\n') == '0\n'
    assert solve('10 10 10\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\nYYYYYYYYYY\n') == '10\n'
    assert solve('8 9 1\nNYNNYYYYN\nNNNYNYNNY\nYYNYNYNNN\nNYYYNYNNN\nYNYNYNYYN\nYYNNYYYYY\nYYYYNYNYY\nNYYNNYYYY\n') == '9\n'
    assert solve('5 2 3\nNN\nNY\nYY\nNN\nNY\n') == '1\n'
    assert solve('6 4 5\nYNNY\nNYYY\nNNNY\nYNYN\nYYYN\nYNNY\n') == '0\n'
    assert solve('6 1 3\nY\nY\nY\nY\nY\nN\n') == '1\n'
    assert solve('6 2 2\nYN\nNN\nYN\nNN\nYN\nNN\n') == '1\n'
    assert solve('2 4 2\nNYNY\nNYNY\n') == '2\n'
    assert solve('9 6 3\nNYYYYN\nNNNYYN\nYYYYYY\nNYNNNN\nYNNYNY\nNNNNNY\nYNNYNN\nYYYYNY\nNNYYYY\n') == '6\n'
    assert solve('6 9 6\nYYYYNYNNN\nYNNYNNNYN\nNYYYNNNYY\nNYYYNNNNY\nYYNYNNNYY\nYYYNYYNNN\n') == '0\n'
    assert solve('9 7 8\nYNNNNYN\nNNNYYNN\nNNYYYNY\nNYYNYYY\nNNYYNYN\nNYYYNNY\nYYNYNYY\nNYYYYYY\nNNYYNYN\n') == '0\n'
    assert solve('9 1 6\nN\nN\nY\nN\nY\nY\nY\nY\nY\n') == '1\n'
    assert solve('7 7 2\nNNYNNYN\nNNNYYNY\nNNNYYNY\nYNNNNNY\nNNYNYYY\nYYNNYYN\nNNYYYNY\n') == '6\n'
    assert solve('8 4 2\nYNYY\nYNYY\nYNNN\nNNNN\nNYNN\nYNNN\nNNYN\nNYNN\n') == '4\n'
    assert solve('9 10 7\nNNYNNYYYYY\nYNYYNYYNYN\nNYNYYNNNNY\nYYYYYYYYYN\nYYNYNYYNNN\nYYYNNYYYYY\nNYYYYYNNNN\nNYNNYYYYNN\nYYYYYNNYYY\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
