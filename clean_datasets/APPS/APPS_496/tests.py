import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('836 624 412 200\n') == '-12\n'
    assert solve('1 334 667 1000\n') == '1333\n'
    assert solve('501 451 400 350\n') == '42\n'
    assert solve('836 624 412 200\n') == '-12\n'
    assert solve('1 334 667 1000\n') == '1333\n'
    assert solve('11 234 457 680\n') == '903\n'
    assert solve('640 431 222 13\n') == '-196\n'
    assert solve('1 1 1 1\n') == '1\n'
    assert solve('1 10 100 1000\n') == '10000\n'
    assert solve('3 18 108 648\n') == '3888\n'
    assert solve('512 384 288 216\n') == '162\n'
    assert solve('891 297 99 33\n') == '11\n'
    assert solve('64 160 400 1000\n') == '2500\n'
    assert solve('501 451 400 350\n') == '42\n'
    assert solve('501 450 400 350\n') == '42\n'
    assert solve('4 32 48 64\n') == '42\n'
    assert solve('9 8 7 5\n') == '42\n'
    assert solve('992 994 998 1000\n') == '42\n'
    assert solve('2 6 6 8\n') == '42\n'
    assert solve('2 4 8 8\n') == '42\n'
    print('OK')

if __name__ == '__main__':
    main()
