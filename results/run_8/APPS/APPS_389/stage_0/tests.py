import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('15 20\n') == '3\n'
    assert solve('14 8\n') == '-1\n'
    assert solve('6 6\n') == '0\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 1024\n') == '10\n'
    assert solve('1024 729\n') == '16\n'
    assert solve('1024 1048576\n') == '10\n'
    assert solve('36 30\n') == '3\n'
    assert solve('100 10\n') == '2\n'
    assert solve('21 35\n') == '2\n'
    assert solve('9900 7128\n') == '5\n'
    assert solve('7920 9900\n') == '3\n'
    assert solve('576000 972000\n') == '7\n'
    assert solve('691200 583200\n') == '8\n'
    assert solve('607500 506250\n') == '3\n'
    assert solve('881280 765000\n') == '9\n'
    assert solve('800000 729000\n') == '13\n'
    assert solve('792000 792000\n') == '0\n'
    assert solve('513600 513600\n') == '0\n'
    assert solve('847500 610200\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
