import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 3\n1 0\n1 0\n') == '2\n1 0\n2 0\n'
    assert solve('2\n1 1\n1 0\n') == '1\n0 1\n'
    assert solve('10\n3 13\n2 6\n1 5\n3 5\n1 3\n2 2\n2 6\n1 6\n1 3\n2 3\n') == '9\n2 5\n4 3\n7 6\n8 3\n5 0\n6 1\n3 9\n1 0\n9 0\n'
    assert solve('10\n1 2\n1 7\n1 0\n1 8\n0 0\n1 9\n0 0\n1 1\n1 3\n1 5\n') == '4\n0 2\n1 7\n3 8\n5 9\n'
    assert solve('5\n1 1\n2 2\n2 2\n2 6\n1 3\n') == '4\n0 1\n4 3\n1 2\n3 2\n'
    assert solve('10\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n') == '0\n'
    assert solve('11\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n1 8\n1 7\n0 0\n0 0\n') == '1\n7 8\n'
    assert solve('12\n0 0\n1 3\n0 0\n1 1\n0 0\n1 7\n0 0\n1 5\n0 0\n0 0\n0 0\n0 0\n') == '2\n1 3\n5 7\n'
    assert solve('13\n2 7\n0 0\n0 0\n2 11\n2 7\n2 14\n2 3\n2 1\n1 11\n3 15\n1 6\n2 11\n1 9\n') == '10\n8 11\n10 6\n12 9\n11 3\n6 9\n3 0\n9 5\n0 4\n5 7\n4 7\n'
    assert solve('14\n1 10\n1 9\n3 4\n1 2\n0 0\n1 11\n1 12\n1 10\n1 10\n2 10\n3 15\n3 14\n2 4\n0 0\n') == '10\n0 10\n1 9\n3 2\n5 11\n6 12\n7 10\n8 10\n9 11\n12 2\n11 2\n'
    assert solve('15\n0 0\n1 6\n3 2\n1 13\n2 15\n2 5\n1 1\n2 1\n1 4\n1 2\n0 0\n1 14\n0 0\n1 3\n2 9\n') == '9\n1 6\n3 13\n8 4\n9 2\n11 14\n4 7\n14 2\n7 5\n2 5\n'
    assert solve('16\n1 10\n2 13\n1 13\n2 1\n1 3\n2 2\n1 14\n0 0\n1 1\n1 14\n1 0\n0 0\n0 0\n1 2\n2 15\n0 0\n') == '8\n0 10\n2 13\n4 3\n6 14\n8 1\n9 14\n3 5\n1 5\n'
    assert solve('17\n0 0\n2 6\n0 0\n2 11\n0 0\n1 13\n1 3\n1 10\n0 0\n1 1\n1 7\n0 0\n0 0\n3 9\n0 0\n2 12\n0 0\n') == '7\n5 13\n6 3\n7 10\n9 1\n3 13\n1 15\n13 15\n'
    assert solve('18\n0 0\n0 0\n2 19\n1 2\n2 29\n0 0\n1 7\n1 6\n1 12\n1 13\n0 0\n1 12\n4 23\n1 9\n0 0\n0 0\n2 14\n1 4\n') == '9\n3 2\n6 7\n8 12\n9 13\n11 12\n17 4\n2 16\n4 12\n16 12\n'
    assert solve('19\n1 13\n0 0\n1 9\n1 11\n1 11\n2 3\n2 30\n0 0\n1 5\n1 2\n0 0\n5 29\n1 6\n2 11\n0 0\n0 0\n0 0\n0 0\n2 13\n') == '10\n0 13\n2 9\n3 11\n4 11\n8 5\n12 6\n13 11\n5 11\n6 18\n11 18\n'
    assert solve('20\n0 0\n2 15\n0 0\n2 7\n1 1\n0 0\n0 0\n0 0\n1 9\n2 11\n0 0\n1 1\n0 0\n0 0\n1 3\n0 0\n0 0\n0 0\n0 0\n0 0\n') == '5\n4 1\n8 9\n11 1\n14 3\n9 3\n'
    assert solve('1\n0 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
