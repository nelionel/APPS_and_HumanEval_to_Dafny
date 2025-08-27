import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n1 2 3\n1 4 5\n4 6 7\n') == '1 2 3 3 2 2 1 \n'
    assert solve('9 3\n3 6 9\n2 5 8\n1 4 7\n') == '1 1 1 2 2 2 3 3 3 \n'
    assert solve('5 2\n4 1 5\n3 1 2\n') == '2 3 1 1 3 \n'
    assert solve('14 5\n1 5 3\n13 10 11\n6 3 8\n14 9 2\n7 4 12\n') == '1 3 3 2 2 2 1 1 2 2 3 3 1 1 \n'
    assert solve('14 6\n14 3 13\n10 14 5\n6 2 10\n7 13 9\n12 11 8\n1 4 9\n') == '2 2 2 3 2 1 2 3 1 3 2 1 3 1 \n'
    assert solve('14 6\n11 13 10\n3 10 14\n2 7 12\n13 1 9\n5 11 4\n8 6 5\n') == '1 1 2 2 3 2 2 1 3 3 1 3 2 1 \n'
    assert solve('13 5\n13 6 2\n13 3 8\n11 4 7\n10 9 5\n1 12 6\n') == '3 3 3 2 3 2 3 2 2 1 1 1 1 \n'
    assert solve('14 6\n5 4 8\n5 7 12\n3 6 12\n7 11 14\n10 13 2\n10 1 9\n') == '3 3 3 2 1 1 3 3 2 1 2 2 2 1 \n'
    assert solve('14 5\n4 13 2\n7 2 11\n6 1 5\n14 12 8\n10 3 9\n') == '2 3 2 1 3 1 2 3 3 1 1 2 2 1 \n'
    assert solve('14 6\n2 14 5\n3 4 5\n6 13 14\n7 13 12\n8 10 11\n9 6 1\n') == '1 1 1 2 3 3 3 1 2 2 3 2 1 2 \n'
    assert solve('14 6\n7 14 12\n6 1 12\n13 5 2\n2 3 9\n7 4 11\n5 8 10\n') == '2 3 2 3 2 1 1 1 1 3 2 3 1 2 \n'
    assert solve('13 6\n8 7 6\n11 7 3\n13 9 3\n12 1 13\n8 10 4\n2 7 5\n') == '3 1 3 2 3 3 2 1 2 3 1 2 1 \n'
    assert solve('13 5\n8 4 3\n1 9 5\n6 2 11\n12 10 4\n7 10 13\n') == '1 2 3 2 3 1 3 1 2 1 3 3 2 \n'
    assert solve('20 8\n16 19 12\n13 3 5\n1 5 17\n10 19 7\n8 18 2\n3 11 14\n9 20 12\n4 15 6\n') == '2 3 2 1 3 3 3 1 1 1 1 3 1 3 2 1 1 2 2 2 \n'
    assert solve('19 7\n10 18 14\n5 9 11\n9 17 7\n3 15 4\n6 8 12\n1 2 18\n13 16 19\n') == '3 1 1 3 1 1 3 2 2 1 3 3 1 3 2 2 1 2 3 \n'
    assert solve('18 7\n17 4 13\n7 1 6\n16 9 13\n9 2 5\n11 12 17\n14 8 10\n3 15 18\n') == '2 1 1 2 3 3 1 2 2 3 2 3 3 1 2 1 1 3 \n'
    assert solve('20 7\n8 5 11\n3 19 20\n16 1 17\n9 6 2\n7 18 13\n14 12 18\n10 4 15\n') == '2 3 1 2 2 2 1 1 1 1 3 1 3 3 3 1 3 2 2 3 \n'
    assert solve('20 7\n6 11 20\n19 5 2\n15 10 12\n3 7 8\n9 1 6\n13 17 18\n14 16 4\n') == '3 3 1 3 2 1 2 3 2 2 2 3 1 1 1 2 2 3 1 3 \n'
    assert solve('18 7\n15 5 1\n6 11 4\n14 8 17\n11 12 13\n3 8 16\n9 4 7\n2 18 10\n') == '3 1 1 3 2 1 1 2 2 3 2 1 3 1 1 3 3 2 \n'
    assert solve('19 7\n3 10 8\n17 7 4\n1 19 18\n2 9 5\n12 11 15\n11 14 6\n13 9 16\n') == '1 1 1 3 3 3 2 3 2 2 2 1 1 1 3 3 1 3 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
