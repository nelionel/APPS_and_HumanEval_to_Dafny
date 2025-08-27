import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n....\n..*.\n...*\n..**\n') == '3\n'
    assert solve('1 3\n*.*\n') == '3\n'
    assert solve('2 1\n.\n*\n') == '1\n'
    assert solve('1 1\n*\n') == '1\n'
    assert solve('1 2\n.*\n') == '1\n'
    assert solve('1 2\n*.\n') == '1\n'
    assert solve('1 2\n**\n') == '2\n'
    assert solve('2 1\n.\n*\n') == '1\n'
    assert solve('2 1\n*\n.\n') == '1\n'
    assert solve('2 1\n*\n*\n') == '2\n'
    assert solve('5 3\n..*\n.**\n..*\n...\n..*\n') == '5\n'
    assert solve('7 10\n..........\n......*...\n....**..*.\n...**.....\n...*......\n..........\n..**.*....\n') == '7\n'
    assert solve('3 9\n.........\n......*..\n.........\n') == '1\n'
    assert solve('4 3\n...\n..*\n*..\n...\n') == '3\n'
    assert solve('1 1\n*\n') == '1\n'
    assert solve('1 2\n*.\n') == '1\n'
    assert solve('1 2\n**\n') == '2\n'
    assert solve('1 3\n.**\n') == '2\n'
    assert solve('1 3\n*.*\n') == '3\n'
    assert solve('1 4\n..**\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
