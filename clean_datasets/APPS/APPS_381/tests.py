import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == 'YES\n2 1\n1 2\n'
    assert solve('3\n') == 'YES\n10 15\n1 6\n1 2\n1 3\n2 4\n2 5\n3 4\n3 5\n4 5\n6 7\n6 8\n7 9\n7 10\n8 9\n8 10\n9 10\n'
    assert solve('10\n') == 'NO\n'
    assert solve('2\n') == 'NO\n'
    assert solve('4\n') == 'NO\n'
    assert solve('5\n') == 'YES\n14 35\n1 8\n1 2\n1 3\n1 4\n1 5\n2 6\n2 7\n2 4\n2 5\n3 6\n3 7\n3 4\n3 5\n4 6\n4 7\n5 6\n5 7\n6 7\n8 9\n8 10\n8 11\n8 12\n9 13\n9 14\n9 11\n9 12\n10 13\n10 14\n10 11\n10 12\n11 13\n11 14\n12 13\n12 14\n13 14\n'
    assert solve('6\n') == 'NO\n'
    assert solve('7\n') == 'YES\n18 63\n1 10\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n2 8\n2 9\n2 4\n2 5\n2 6\n2 7\n3 8\n3 9\n3 4\n3 5\n3 6\n3 7\n4 8\n4 9\n4 6\n4 7\n5 8\n5 9\n5 6\n5 7\n6 8\n6 9\n7 8\n7 9\n8 9\n10 11\n10 12\n10 13\n10 14\n10 15\n10 16\n11 17\n11 18\n11 13\n11 14\n11 15\n11 16\n12 17\n12 18\n12 13\n12 14\n12 15\n12 16\n13 17\n13 18\n13 15\n13 16\n14 17\n14 18\n14 15\n14 16\n15 17\n15 18\n16 17\n16 18\n17 18\n'
    assert solve('8\n') == 'NO\n'
    assert solve('12\n') == 'NO\n'
    assert solve('14\n') == 'NO\n'
    assert solve('16\n') == 'NO\n'
    assert solve('18\n') == 'NO\n'
    assert solve('20\n') == 'NO\n'
    assert solve('22\n') == 'NO\n'
    assert solve('24\n') == 'NO\n'
    assert solve('26\n') == 'NO\n'
    assert solve('28\n') == 'NO\n'
    assert solve('30\n') == 'NO\n'
    assert solve('32\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
