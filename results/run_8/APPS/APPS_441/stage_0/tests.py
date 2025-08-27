import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 1\n*...*\n') == '2\n'
    assert solve('6 2 3\n*...*.\n') == '4\n'
    assert solve('11 3 10\n.*....**.*.\n') == '7\n'
    assert solve('3 2 3\n***\n') == '0\n'
    assert solve('9 5 3\n*...*...*\n') == '6\n'
    assert solve('9 2 4\n*...*...*\n') == '6\n'
    assert solve('9 2 200000\n*...*...*\n') == '6\n'
    assert solve('1 0 1\n.\n') == '1\n'
    assert solve('20 5 5\n.*.*.........*......\n') == '10\n'
    assert solve('14 3 7\n.*.......*..*.\n') == '10\n'
    assert solve('6 1 3\n*....*\n') == '3\n'
    assert solve('9 2 4\n..*.*....\n') == '6\n'
    assert solve('5 1 2\n...*.\n') == '3\n'
    assert solve('2 2 0\n..\n') == '1\n'
    assert solve('2 0 2\n..\n') == '1\n'
    assert solve('10 1 1\n..........\n') == '2\n'
    assert solve('4 0 1\n....\n') == '1\n'
    assert solve('5 3 3\n...**\n') == '3\n'
    assert solve('3 0 1\n.*.\n') == '1\n'
    assert solve('4 2 2\n....\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
