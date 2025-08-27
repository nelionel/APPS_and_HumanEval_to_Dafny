import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abacaba\n2\n3 6 1\n1 4 2\n') == 'baabcaa\n'
    assert solve('u\n1\n1 1 1\n') == 'u\n'
    assert solve('p\n5\n1 1 5\n1 1 9\n1 1 10\n1 1 10\n1 1 4\n') == 'p\n'
    assert solve('ssssssssss\n5\n5 7 9\n3 9 3\n2 7 1\n7 7 10\n1 9 6\n') == 'ssssssssss\n'
    assert solve('tcpyzttcpo\n10\n2 3 6\n2 4 1\n2 6 9\n7 10 5\n2 3 5\n4 5 6\n3 4 5\n7 9 4\n9 10 7\n1 10 8\n') == 'zctycopttp\n'
    assert solve('yywlblbblw\n10\n4 7 2\n3 8 2\n4 10 6\n4 7 1\n3 9 6\n1 7 3\n3 7 3\n3 7 1\n1 8 7\n2 7 5\n') == 'bylwlwylbb\n'
    assert solve('thisisahacktest\n1\n1 2 1\n') == 'htisisahacktest\n'
    assert solve('ozozumuhackleyan\n1\n1 4 1\n') == 'zozoumuhackleyan\n'
    assert solve('lacongaithattuyet\n1\n1 1 1\n') == 'lacongaithattuyet\n'
    print('OK')

if __name__ == '__main__':
    main()
