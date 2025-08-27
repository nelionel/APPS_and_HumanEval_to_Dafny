import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 3\n1 2\n2 2\n2 1\n') == '0\n'
    assert solve('1 5 3\n1 3\n1 1\n1 5\n') == '2\n'
    assert solve('4 3 6\n1 2\n1 3\n2 2\n2 3\n3 1\n3 3\n') == '1\n'
    assert solve('20 20 80\n5 3\n13 13\n8 5\n2 9\n12 16\n1 11\n15 11\n3 20\n10 7\n5 4\n11 2\n5 20\n14 8\n5 1\n8 13\n11 5\n19 2\n15 12\n12 7\n16 5\n17 3\n12 2\n17 16\n12 3\n12 6\n18 20\n2 20\n9 1\n5 10\n9 18\n17 1\n17 10\n20 1\n12 12\n19 14\n7 8\n2 19\n6 14\n5 6\n15 2\n18 14\n5 7\n14 14\n17 2\n20 20\n11 6\n18 15\n10 5\n20 3\n1 8\n18 8\n6 3\n9 7\n14 20\n15 1\n7 14\n13 17\n3 18\n18 9\n14 13\n6 10\n19 13\n11 11\n17 8\n3 5\n9 12\n12 17\n19 1\n19 15\n11 12\n5 9\n1 9\n3 13\n5 14\n9 15\n18 11\n20 12\n4 20\n3 9\n8 2\n') == '0\n'
    assert solve('2 2 2\n1 1\n2 2\n') == '1\n'
    assert solve('13 17 20\n6 14\n5 16\n2 1\n11 6\n4 10\n4 15\n8 14\n2 11\n10 6\n5 11\n2 4\n4 8\n2 10\n1 13\n11 13\n2 5\n7 13\n9 7\n2 15\n8 11\n') == '10\n'
    assert solve('2 2 4\n1 1\n1 2\n2 1\n2 2\n') == '0\n'
    assert solve('1 250 0\n') == '250\n'
    assert solve('20 20 0\n') == '39\n'
    assert solve('2 2 0\n') == '3\n'
    assert solve('20 10 20\n9 5\n15 6\n17 10\n14 1\n18 7\n7 4\n2 3\n19 6\n6 6\n16 10\n5 2\n3 5\n12 6\n10 6\n11 1\n4 1\n20 5\n13 8\n1 9\n8 7\n') == '9\n'
    assert solve('20 20 39\n13 7\n12 3\n16 1\n11 1\n11 4\n10 14\n9 20\n5 12\n5 18\n14 17\n6 3\n17 13\n19 14\n2 14\n6 4\n15 13\n15 5\n5 10\n16 16\n9 7\n15 8\n9 15\n3 7\n1 14\n18 1\n12 7\n14 2\n7 16\n8 14\n9 5\n6 19\n7 14\n4 14\n14 11\n14 9\n9 6\n14 12\n14 13\n20 14\n') == '0\n'
    assert solve('250 250 0\n') == '499\n'
    assert solve('10000 1 0\n') == '10000\n'
    assert solve('20 20 37\n16 11\n14 20\n10 1\n14 4\n20 19\n20 15\n5 15\n19 20\n13 19\n11 19\n18 18\n4 13\n12 12\n1 12\n6 8\n18 6\n7 9\n3 16\n4 7\n9 11\n7 1\n12 5\n18 16\n20 14\n9 16\n15 15\n19 3\n6 15\n18 10\n14 9\n2 11\n18 2\n8 11\n17 9\n4 5\n20 17\n19 7\n') == '2\n'
    assert solve('20 20 20\n18 16\n4 20\n2 5\n7 4\n11 13\n6 10\n20 8\n14 6\n3 12\n5 1\n16 7\n10 9\n1 11\n12 18\n19 15\n13 19\n17 3\n9 17\n15 2\n8 14\n') == '19\n'
    assert solve('2 1 1\n1 1\n') == '1\n'
    assert solve('2 2 3\n1 1\n1 2\n2 2\n') == '0\n'
    assert solve('17 13 20\n16 4\n17 10\n16 1\n15 7\n10 1\n14 6\n6 13\n2 2\n7 10\n12 12\n14 1\n10 4\n12 5\n14 2\n3 1\n12 13\n9 1\n4 1\n5 9\n10 6\n') == '11\n'
    assert solve('250 1 0\n') == '250\n'
    print('OK')

if __name__ == '__main__':
    main()
