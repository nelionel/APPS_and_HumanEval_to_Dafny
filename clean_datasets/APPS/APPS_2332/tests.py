import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4 4\ni loser am the second\n100 1 1 5 10\n1 1\n1 3\n2 2 5\n1 4\ni am the second\n') == '107'
    assert solve('5 4 4\ni loser am the second\n100 20 1 5 10\n1 1\n1 3\n2 2 5\n1 4\ni am the second\n') == '116'
    assert solve('1 1 1\na\n1000000000\n1 1\na\n') == '1000000000'
    assert solve('1 1 10\na\n1000000000\n1 1\na a a a a a a a a a\n') == '10000000000'
    print('OK')

if __name__ == '__main__':
    main()
