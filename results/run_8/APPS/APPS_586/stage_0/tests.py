import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '0\n'
    assert solve('2 3\n') == '6\n'
    assert solve('49 1808\n') == '359087121\n'
    assert solve('2 1\n') == '0\n'
    assert solve('2 2\n') == '2\n'
    assert solve('2 4\n') == '6\n'
    assert solve('3 1\n') == '0\n'
    assert solve('3 2\n') == '2\n'
    assert solve('3 3\n') == '10\n'
    assert solve('3 4\n') == '14\n'
    assert solve('3 5\n') == '22\n'
    assert solve('3 6\n') == '22\n'
    assert solve('3 7\n') == '30\n'
    assert solve('3 8\n') == '30\n'
    assert solve('3 9\n') == '30\n'
    assert solve('4 1\n') == '0\n'
    assert solve('4 2\n') == '2\n'
    assert solve('4 3\n') == '18\n'
    assert solve('4 4\n') == '26\n'
    assert solve('4 5\n') == '62\n'
    print('OK')

if __name__ == '__main__':
    main()
