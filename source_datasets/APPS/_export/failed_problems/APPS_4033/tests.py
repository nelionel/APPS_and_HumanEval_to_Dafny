import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n') == '12\n'
    assert solve('3 9\n') == '14\n'
    assert solve('9 3\n') == '14\n'
    assert solve('3 6\n') == '12\n'
    assert solve('506 2708\n') == '3218\n'
    assert solve('11 24\n') == '24\n'
    assert solve('92 91\n') == '128\n'
    assert solve('58 53\n') == '80\n'
    assert solve('39 97\n') == '50\n'
    assert solve('47 96\n') == '48\n'
    assert solve('49 39\n') == '38\n'
    assert solve('76 100\n') == '54\n'
    assert solve('97821761637600 97821761637600\n') == '55949068\n'
    assert solve('65214507758400 97821761637600\n') == '51074268\n'
    assert solve('97821761637600 65214507758400\n') == '51074268\n'
    assert solve('10293281928930 11003163441270\n') == '18459236\n'
    assert solve('11003163441270 11003163441270\n') == '18764374\n'
    assert solve('1 1\n') == '6\n'
    assert solve('1 2\n') == '8\n'
    assert solve('2 2\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
