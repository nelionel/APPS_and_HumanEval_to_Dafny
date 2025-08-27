import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 8 6\n') == 'Yes\n'
    assert solve('3 9 3\n') == 'Yes\n'
    assert solve('8 5 20\n') == 'No\n'
    assert solve('1 1 1\n') == 'Yes\n'
    assert solve('54 82 100\n') == 'Yes\n'
    assert solve('1 100 100\n') == 'Yes\n'
    assert solve('100 99 99\n') == 'No\n'
    assert solve('8 20 5\n') == 'No\n'
    assert solve('68 91 90\n') == 'Yes\n'
    assert solve('92 35 39\n') == 'No\n'
    assert solve('20 84 93\n') == 'Yes\n'
    assert solve('44 28 47\n') == 'No\n'
    assert solve('68 73 96\n') == 'Yes\n'
    assert solve('92 17 54\n') == 'No\n'
    assert solve('20 61 100\n') == 'Yes\n'
    assert solve('44 2 53\n') == 'No\n'
    assert solve('68 54 3\n') == 'No\n'
    assert solve('58 92 33\n') == 'No\n'
    assert solve('2 1 2\n') == 'No\n'
    assert solve('2 2 1\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
