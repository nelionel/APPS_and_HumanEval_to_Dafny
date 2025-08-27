import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 4 3 2\n2 3 3 12 1\n') == '22'
    assert solve('10\n13 2 7 11 8 4 9 8 5 1\n5 7 18 9 2 3 0 11 8 6\n') == '46'
    assert solve('25\n12 30 38 109 81 124 80 33 38 48 29 78 96 48 96 27 80 77 102 65 80 113 31 118 35\n25 64 95 13 12 6 111 80 85 16 61 119 23 65 73 65 20 95 124 18 28 79 125 106 116\n') == '254'
    assert solve('20\n64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64\n64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64 64\n') == '128'
    assert solve('1\n1000000000\n1000000000\n') == '2000000000'
    assert solve('1\n0\n0\n') == '0'
    assert solve('2\n7 16\n16 7\n') == '46'
    assert solve('4\n6 0 0 0\n0 0 0 1\n') == '7'
    assert solve('8\n1 2 4 8 16 32 64 128\n1 2 4 8 16 32 64 128\n') == '510'
    assert solve('1\n2\n3\n') == '5'
    assert solve('1\n4\n3\n') == '7'
    assert solve('1\n1\n1\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
