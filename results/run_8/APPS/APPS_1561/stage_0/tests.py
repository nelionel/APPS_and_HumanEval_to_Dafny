import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 2\n**.\n...\n') == '3\n'
    assert solve('1 2 2\n..\n') == '1\n'
    assert solve('3 3 4\n.*.\n*.*\n.*.\n') == '0\n'
    assert solve('4 4 2\n....\n....\n....\n....\n') == '24\n'
    assert solve('1 1 1\n.\n') == '1\n'
    assert solve('1 1 1\n*\n') == '0\n'
    assert solve('2 2 2\n.*\n*.\n') == '0\n'
    assert solve('1 1 1000\n.\n') == '0\n'
    assert solve('1 1 2000\n*\n') == '0\n'
    assert solve('5 5 3\n.....\n.....\n*...*\n*....\n.*...\n') == '18\n'
    assert solve('3 3 1\n.*.\n.*.\n.*.\n') == '6\n'
    assert solve('2 3 1\n**.\n...\n') == '4\n'
    assert solve('2 2 1\n..\n..\n') == '4\n'
    assert solve('3 3 1\n...\n...\n...\n') == '9\n'
    assert solve('2 3 1\n...\n...\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
