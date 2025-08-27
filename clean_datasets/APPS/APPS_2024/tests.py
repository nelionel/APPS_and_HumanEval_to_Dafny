import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 4 9\n') == '20\n'
    assert solve('4\n4 3 2 1\n') == '0\n'
    assert solve('3\n4 2 1\n') == '6\n'
    assert solve('8\n42 1337 13 37 420 666 616 97\n') == '19200\n'
    assert solve('10\n319645572 758298525 812547177 459359946 355467212 304450522 807957797 916787906 239781206 242840396\n') == '0\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('2\n500000000 1000000000\n') == '2\n'
    assert solve('2\n500000001 1000000000\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
