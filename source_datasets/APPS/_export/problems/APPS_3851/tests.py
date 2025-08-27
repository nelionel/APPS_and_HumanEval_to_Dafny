import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n1 1\n') == '1 6\n'
    assert solve('3 2\n0 0\n') == '1 3\n'
    assert solve('1 10\n5 3\n') == '5 5\n'
    assert solve('3 3\n1 0\n') == '9 9\n'
    assert solve('4 3\n1 1\n') == '1 12\n'
    assert solve('5 5\n2 2\n') == '1 25\n'
    assert solve('6 3\n1 1\n') == '1 18\n'
    assert solve('3 10\n1 3\n') == '5 15\n'
    assert solve('2 1\n0 0\n') == '1 2\n'
    assert solve('1 100\n0 0\n') == '1 1\n'
    assert solve('39 17\n8 5\n') == '17 663\n'
    assert solve('147 149\n74 33\n') == '149 21903\n'
    assert solve('100000 100\n21 29\n') == '64 2500000\n'
    assert solve('100000 100000\n50000 50000\n') == '1 100000\n'
    assert solve('16127 18181\n6581 2408\n') == '18181 293204987\n'
    assert solve('96557 28657\n2964 7036\n') == '28657 2767033949\n'
    assert solve('96557 4\n0 2\n') == '2 193114\n'
    assert solve('2 98763\n10021 19979\n') == '32921 197526\n'
    assert solve('10 99990\n3 7\n') == '9999 499950\n'
    assert solve('99999 23782\n0 0\n') == '1 99999\n'
    print('OK')

if __name__ == '__main__':
    main()
