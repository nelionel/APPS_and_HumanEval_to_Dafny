import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4 8 2\n') == '2'
    assert solve('3\n3 5 6\n') == '5'
    assert solve('2\n50000 100000\n') == '1'
    assert solve('2\n99999 99998\n') == '2'
    assert solve('17\n1 2 4 8 16 32 64 128 256 512 1024 2048 4096 8192 16384 32768 65536\n') == '72'
    assert solve('19\n1 2 3 4 6 8 16 32 64 128 256 512 1024 2048 4096 8192 16384 32768 65536\n') == '90'
    assert solve('20\n1 2 3 4 6 8 16 20 32 64 128 256 512 1024 2048 4096 8192 16384 32768 65536\n') == '99'
    assert solve('20\n1 2 3 4 6 8 16 32 64 128 256 512 1024 2048 4096 8192 16384 32768 65536 100000\n') == '113'
    assert solve('7\n7 4096 8192 16384 32768 65536 100000\n') == '51'
    assert solve('9\n7 4096 8192 16384 32768 65536 100000 100000 100000\n') == '108'
    assert solve('10\n7 4096 8192 16384 32768 65536 100000 100000 100000 100000\n') == '136'
    assert solve('7\n99994 99995 99996 99997 99998 99999 100000\n') == '37'
    assert solve('16\n100000 50000 25000 12500 6250 3125 1562 781 390 195 97 48 24 12 6 3\n') == '76'
    assert solve('17\n100000 99999 49999 24999 12499 6249 3124 1562 781 390 195 97 48 24 12 6 3\n') == '87'
    assert solve('2\n99999 100000\n') == '12'
    assert solve('1\n100000\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
