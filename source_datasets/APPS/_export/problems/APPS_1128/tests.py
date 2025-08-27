import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 5\n') == 'No\n'
    assert solve('3 6\n') == 'Yes\n'
    assert solve('1 8\n') == 'Yes\n'
    assert solve('2 3\n') == 'No\n'
    assert solve('3 24\n') == 'Yes\n'
    assert solve('1 1\n') == 'Yes\n'
    assert solve('100000 100000\n') == 'Yes\n'
    assert solve('1 99989\n') == 'No\n'
    assert solve('512 2\n') == 'Yes\n'
    assert solve('100 24\n') == 'No\n'
    assert solve('1 100000\n') == 'No\n'
    assert solve('100000 1\n') == 'Yes\n'
    assert solve('3 99929\n') == 'No\n'
    assert solve('99961 99971\n') == 'No\n'
    assert solve('1 65536\n') == 'Yes\n'
    assert solve('4 65536\n') == 'Yes\n'
    assert solve('3 65536\n') == 'Yes\n'
    assert solve('32768 65536\n') == 'Yes\n'
    assert solve('65535 65536\n') == 'Yes\n'
    assert solve('1 65535\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
