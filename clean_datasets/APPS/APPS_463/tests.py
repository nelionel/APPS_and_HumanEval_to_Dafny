import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2 3 7\n') == '1\n'
    assert solve('2 228\n1 1\n') == '0\n'
    assert solve('3 7\n1 2 3\n') == '-1\n'
    assert solve('4 3\n1 2 7 15\n') == '2\n'
    assert solve('4 3\n7 3 2 1\n') == '1\n'
    assert solve('5 132\n10060 81912 13624 40413 19012\n') == '2\n'
    assert solve('3 32768\n95911 33435 56607\n') == '2\n'
    assert solve('3 65536\n37707 92596 76353\n') == '2\n'
    assert solve('5 65537\n60825 99853 69251 68402 1266\n') == '2\n'
    assert solve('4 22\n17 49 1028 4\n') == '1\n'
    assert solve('4 3\n7 15 1 17\n') == '1\n'
    assert solve('2 1\n3 5\n') == '2\n'
    assert solve('4 10\n3 6 10 14\n') == '1\n'
    assert solve('4 10\n2 14 11 6\n') == '1\n'
    assert solve('4 5\n13 21 1 11\n') == '1\n'
    assert solve('2 16\n15 14\n') == '2\n'
    assert solve('2 4\n1 2\n') == '2\n'
    assert solve('4 12\n13 14 8 10\n') == '1\n'
    assert solve('4 4\n2 1 4 5\n') == '1\n'
    assert solve('4 2\n4 5 3 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
