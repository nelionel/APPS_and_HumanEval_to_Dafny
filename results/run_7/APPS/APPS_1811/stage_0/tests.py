import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n..\n') == 'YES\n'
    assert solve('5 2\n.#.#.\n') == 'YES\n'
    assert solve('7 3\n.#.###.\n') == 'NO\n'
    assert solve('10 3\n..........\n') == 'YES\n'
    assert solve('2 200\n..\n') == 'YES\n'
    assert solve('2 1\n..\n') == 'YES\n'
    assert solve('2 2\n..\n') == 'YES\n'
    assert solve('2 100000\n..\n') == 'YES\n'
    assert solve('3 1\n.#.\n') == 'NO\n'
    assert solve('3 2\n.#.\n') == 'YES\n'
    assert solve('3 10000\n.#.\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
