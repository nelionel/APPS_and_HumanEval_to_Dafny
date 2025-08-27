import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n') == 'OOOoOooO\n'
    assert solve('15\n') == 'OOOoOooOooooOoo\n'
    assert solve('85\n') == 'OOOoOooOooooOoooooooOooooooooooooOooooooooooooooooooooOoooooooooooooooooooooooooooooo\n'
    assert solve('381\n') == 'OOOoOooOooooOoooooooOooooooooooooOooooooooooooooooooooOoooooooooooooooooooooooooooooooooOooooooooooooooooooooooooooooooooooooooooooooooooooooooOooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooOoooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooOoooo\n'
    assert solve('1\n') == 'O\n'
    assert solve('2\n') == 'OO\n'
    assert solve('3\n') == 'OOO\n'
    assert solve('5\n') == 'OOOoO\n'
    assert solve('17\n') == 'OOOoOooOooooOoooo\n'
    assert solve('49\n') == 'OOOoOooOooooOoooooooOooooooooooooOooooooooooooooo\n'
    assert solve('256\n') == 'OOOoOooOooooOoooooooOooooooooooooOooooooooooooooooooooOoooooooooooooooooooooooooooooooooOooooooooooooooooooooooooooooooooooooooooooooooooooooooOooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooOooooooooooooooooooooooo\n'
    assert solve('61\n') == 'OOOoOooOooooOoooooooOooooooooooooOooooooooooooooooooooOoooooo\n'
    print('OK')

if __name__ == '__main__':
    main()
