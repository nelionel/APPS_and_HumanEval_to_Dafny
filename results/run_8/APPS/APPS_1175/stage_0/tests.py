import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n') == '3\n'
    assert solve('10 100\n') == '604\n'
    assert solve('1 1000000000000000000\n') == '68038601\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 2\n') == '2\n'
    assert solve('1 999999999999999999\n') == '59649993\n'
    assert solve('2 2\n') == '1\n'
    assert solve('2 999999999999999999\n') == '59649992\n'
    assert solve('2 1000000000000000000\n') == '68038600\n'
    assert solve('1 576460752303423487\n') == '491291594\n'
    assert solve('1 576460752303423488\n') == '491291595\n'
    assert solve('576460752303423487 576460752303423488\n') == '2\n'
    assert solve('576460752303423487 1000000000000000000\n') == '576747015\n'
    assert solve('576460752303423488 1000000000000000000\n') == '576747014\n'
    assert solve('999999999999999999 1000000000000000000\n') == '2\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '1\n'
    assert solve('1000000000 1000000000000000000\n') == '857792836\n'
    assert solve('826 845\n') == '72\n'
    assert solve('116560 570906\n') == '540406018\n'
    assert solve('478764844 798697749\n') == '786498436\n'
    print('OK')

if __name__ == '__main__':
    main()
