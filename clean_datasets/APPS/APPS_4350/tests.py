import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 8\n....*...\n...**...\n..*****.\n...**...\n....*...\n........\n') == '2\n3 4 1\n3 5 2\n'
    assert solve('5 5\n.*...\n****.\n.****\n..**.\n.....\n') == '3\n2 2 1\n3 3 1\n3 4 1\n'
    assert solve('5 5\n.*...\n***..\n.*...\n.*...\n.....\n') == '-1\n'
    assert solve('3 3\n*.*\n.*.\n*.*\n') == '-1\n'
    assert solve('3 3\n.*.\n***\n**.\n') == '-1\n'
    assert solve('3 3\n.*.\n***\n.*.\n') == '1\n2 2 1\n'
    assert solve('3 3\n**.\n***\n.*.\n') == '-1\n'
    assert solve('100 3\n...\n...\n...\n...\n...\n...\n...\n*..\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n.*.\n***\n.*.\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n...\n') == '-1\n'
    assert solve('100 3\n.*.\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n***\n**.\n') == '-1\n'
    assert solve('3 3\n...\n...\n...\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
