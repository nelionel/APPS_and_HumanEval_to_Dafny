import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\nabacaba\nbacabaa\n') == '4\n'
    assert solve('5\nzcabd\ndbacz\n') == '0\n'
    assert solve('1\na\nb\n') == '1\n'
    assert solve('5\nahmad\nyogaa\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
