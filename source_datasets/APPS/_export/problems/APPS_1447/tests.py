import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '0.6666666666666666\n'
    assert solve('4 4\n') == '0.4000000000000000\n'
    assert solve('1 2\n') == '1.0000000000000000\n'
    assert solve('2 1\n') == '0.5000000000000000\n'
    assert solve('10 10\n') == '0.1818181818181818\n'
    assert solve('1000 1000\n') == '0.0019980019980020\n'
    assert solve('1 1\n') == '1\n'
    assert solve('987 123\n') == '0.0020170953866492\n'
    assert solve('999 999\n') == '0.0020000000000000\n'
    assert solve('1 999\n') == '1.0000000000000000\n'
    assert solve('998 1\n') == '0.0010020040080160\n'
    assert solve('2 987\n') == '0.7498732894069944\n'
    assert solve('555 543\n') == '0.0035970508143694\n'
    assert solve('321 123\n') == '0.0061956542837219\n'
    assert solve('2 3\n') == '0.7000000000000000\n'
    assert solve('461 1000\n') == '0.0043315295751250\n'
    assert solve('678 231\n') == '0.0029413109179425\n'
    print('OK')

if __name__ == '__main__':
    main()
