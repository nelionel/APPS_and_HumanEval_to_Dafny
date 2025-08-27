import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 1\n1 0\n1 1\n2 0\n') == '1\n'
    assert solve('1\n0 0\n') == '0\n'
    assert solve('1\n6 6\n') == '0\n'
    assert solve('5\n1 5\n4 2\n4 4\n8 1\n8 2\n') == '0\n'
    assert solve('10\n1 7\n2 14\n3 7\n3 13\n5 13\n13 10\n15 12\n17 1\n18 8\n19 0\n') == '2\n'
    assert solve('20\n0 17\n1 8\n1 9\n2 5\n2 11\n3 0\n5 10\n5 13\n6 7\n7 3\n12 13\n13 7\n14 16\n15 10\n15 18\n17 2\n17 12\n18 14\n19 18\n20 17\n') == '18\n'
    assert solve('2\n2 5\n10 7\n') == '0\n'
    assert solve('4\n7 9\n10 2\n12 20\n15 13\n') == '1\n'
    assert solve('10\n2 14\n5 9\n10 16\n12 5\n16 19\n26 23\n30 37\n32 26\n37 33\n40 28\n') == '10\n'
    assert solve('4\n0 0\n0 1\n1 2\n1 1\n') == '1\n'
    assert solve('5\n4 0\n1 3\n0 3\n1 1\n4 2\n') == '1\n'
    assert solve('4\n0 0\n1 0\n2 1\n1 1\n') == '1\n'
    assert solve('8\n0 0\n0 2\n1 3\n1 1\n100 10\n100 11\n101 11\n101 10\n') == '5\n'
    assert solve('4\n0 0\n0 1\n1000000000 0\n1000000000 1\n') == '1\n'
    assert solve('4\n0 0\n0 1\n1 1\n1 0\n') == '1\n'
    assert solve('8\n0 0\n1 1\n3 1\n2 0\n100 10\n100 11\n101 11\n101 10\n') == '5\n'
    assert solve('4\n0 0\n1 1\n0 1\n1 0\n') == '1\n'
    assert solve('4\n0 0\n0 2\n1 3\n1 1\n') == '1\n'
    assert solve('6\n20 2\n20 3\n0 0\n0 1\n1 1\n1 0\n') == '3\n'
    assert solve('4\n3 3\n4 4\n6 4\n5 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
