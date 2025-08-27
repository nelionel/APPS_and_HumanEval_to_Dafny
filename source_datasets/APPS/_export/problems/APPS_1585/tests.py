import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 20\n') == '3\n'
    assert solve('25 100\n') == '3\n'
    assert solve('314159265 358979323846264338\n') == '31\n'
    assert solve('1 1000000000000000000\n') == '60\n'
    assert solve('2 7\n') == '2\n'
    assert solve('2 8\n') == '3\n'
    assert solve('275278675 992237867823568722\n') == '32\n'
    assert solve('1 576460752303423488\n') == '60\n'
    assert solve('1 576460752303423487\n') == '59\n'
    assert solve('52627 828929983\n') == '14\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '1\n'
    assert solve('1 1\n') == '1\n'
    assert solve('10000 10995116277760000\n') == '41\n'
    assert solve('8 17\n') == '2\n'
    assert solve('31 123456789987654321\n') == '52\n'
    print('OK')

if __name__ == '__main__':
    main()
