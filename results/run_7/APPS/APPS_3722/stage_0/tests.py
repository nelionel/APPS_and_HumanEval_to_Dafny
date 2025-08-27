import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nA\nB\nB\nA\n') == '2\n'
    assert solve('1000\nB\nB\nB\nB\n') == '1\n'
    assert solve('2\nB\nA\nA\nA\n') == '1\n'
    assert solve('2\nA\nB\nA\nA\n') == '1\n'
    assert solve('2\nB\nB\nA\nA\n') == '1\n'
    assert solve('2\nA\nA\nB\nA\n') == '1\n'
    assert solve('2\nB\nA\nB\nA\n') == '1\n'
    assert solve('2\nA\nB\nB\nA\n') == '1\n'
    assert solve('2\nB\nB\nB\nA\n') == '1\n'
    assert solve('2\nA\nA\nA\nB\n') == '1\n'
    assert solve('2\nB\nA\nA\nB\n') == '1\n'
    assert solve('2\nA\nB\nA\nB\n') == '1\n'
    assert solve('2\nB\nB\nA\nB\n') == '1\n'
    assert solve('2\nA\nA\nB\nB\n') == '1\n'
    assert solve('2\nB\nA\nB\nB\n') == '1\n'
    assert solve('2\nA\nB\nB\nB\n') == '1\n'
    assert solve('2\nB\nB\nB\nB\n') == '1\n'
    assert solve('2\nA\nA\nA\nA\n') == '1\n'
    assert solve('3\nB\nA\nA\nA\n') == '1\n'
    assert solve('3\nA\nB\nA\nA\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
