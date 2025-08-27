import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 1 2 5 1\n') == '     /\\     \n  /\\/  \\    \n /      \\   \n/        \\  \n          \\/\n'
    assert solve('3\n1 5 1\n') == '/\\     \n  \\    \n   \\   \n    \\  \n     \\/\n'
    assert solve('2\n1 1\n') == '/\\\n'
    assert solve('2\n2 1\n') == ' /\\\n/  \n'
    assert solve('2\n1 2\n') == '/\\ \n  \\\n'
    assert solve('2\n2 2\n') == ' /\\ \n/  \\\n'
    assert solve('3\n1 1 1\n') == '/\\/\n'
    assert solve('4\n1 1 1 1\n') == '/\\/\\\n'
    assert solve('4\n1 1 2 1\n') == '   /\\\n/\\/  \n'
    assert solve('4\n1 1 2 2\n') == '   /\\ \n/\\/  \\\n'
    assert solve('4\n1 2 2 2\n') == '/\\  /\\ \n  \\/  \\\n'
    assert solve('4\n2 2 2 2\n') == ' /\\  /\\ \n/  \\/  \\\n'
    assert solve('5\n1 1 1 1 1\n') == '/\\/\\/\n'
    assert solve('5\n1 2 1 1 1\n') == '/\\    \n  \\/\\/\n'
    assert solve('5\n2 1 1 2 1\n') == ' /\\/\\  \n/    \\/\n'
    assert solve('5\n2 1 1 1 3\n') == '       /\n      / \n /\\/\\/  \n/       \n'
    assert solve('5\n2 2 1 2 2\n') == ' /\\      \n/  \\/\\  /\n      \\/ \n'
    assert solve('5\n2 1 2 3 2\n') == '    /\\    \n /\\/  \\  /\n/      \\/ \n'
    assert solve('3\n2 1 1\n') == ' /\\/\n/   \n'
    assert solve('3\n1 1 2\n') == '   /\n/\\/ \n'
    print('OK')

if __name__ == '__main__':
    main()
