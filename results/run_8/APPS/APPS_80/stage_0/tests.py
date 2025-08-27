import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 1 2\n') == '2\n'
    assert solve('1 12 1 12\n') == '4\n'
    assert solve('50 100 3 30\n') == '0\n'
    assert solve('1 1000000000 1 1000000000\n') == '4\n'
    assert solve('1 1000000000 158260522 200224287\n') == '0\n'
    assert solve('1 1000000000 2 755829150\n') == '8\n'
    assert solve('1 1000000000 158260522 158260522\n') == '1\n'
    assert solve('1 1000000000 877914575 877914575\n') == '1\n'
    assert solve('232 380232688 116 760465376\n') == '30\n'
    assert solve('47259 3393570 267 600661890\n') == '30\n'
    assert solve('1 1000000000 1 672672000\n') == '64\n'
    assert solve('1000000000 1000000000 1000000000 1000000000\n') == '1\n'
    assert solve('1 1000000000 1 649209600\n') == '32\n'
    assert solve('1 1000000000 1 682290000\n') == '32\n'
    assert solve('1 1000000000 1 228614400\n') == '16\n'
    assert solve('1 1000000000 1 800280000\n') == '32\n'
    assert solve('1 1000000000 1 919987200\n') == '16\n'
    assert solve('1 1000000000 1 456537870\n') == '64\n'
    assert solve('1 1000000000 1 7198102\n') == '8\n'
    assert solve('1 1000000000 1 58986263\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
