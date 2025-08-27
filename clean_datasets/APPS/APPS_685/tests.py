import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n2 5\n7 9\n10 11\n') == '10\n'
    assert solve('5 10\n5 7\n11 12\n16 20\n25 26\n30 33\n') == '18\n'
    assert solve('1 1000000000\n1 1000000000\n') == '1999999999\n'
    assert solve('1 1000000000\n999999999 1000000000\n') == '1000000001\n'
    assert solve('5 10\n3 4\n10 11\n12 13\n14 16\n18 20\n') == '16\n'
    assert solve('5 10\n2 4\n5 6\n7 9\n16 18\n19 20\n') == '17\n'
    assert solve('5 10\n2 4\n7 9\n11 12\n16 17\n18 19\n') == '16\n'
    assert solve('5 10\n1 2\n3 4\n7 8\n9 13\n15 17\n') == '19\n'
    assert solve('5 10\n1 6\n7 8\n11 13\n14 17\n18 19\n') == '22\n'
    assert solve('5 10\n5 6\n7 11\n13 14\n16 17\n18 20\n') == '19\n'
    assert solve('5 10\n2 4\n7 11\n13 15\n16 17\n19 20\n') == '20\n'
    assert solve('5 10\n2 4\n7 8\n11 14\n15 18\n19 20\n') == '20\n'
    assert solve('5 10\n2 5\n6 8\n9 10\n12 14\n18 19\n') == '19\n'
    assert solve('5 10\n2 3\n4 5\n6 7\n10 14\n16 20\n') == '21\n'
    assert solve('5 10\n4 5\n6 8\n9 10\n11 13\n16 17\n') == '17\n'
    assert solve('5 10\n3 5\n6 10\n12 13\n15 16\n19 20\n') == '19\n'
    assert solve('5 10\n3 4\n5 7\n8 11\n13 14\n16 17\n') == '18\n'
    assert solve('5 10\n2 3\n4 5\n8 11\n14 18\n19 20\n') == '20\n'
    assert solve('5 10\n4 5\n6 8\n11 14\n15 16\n18 20\n') == '19\n'
    assert solve('5 10\n2 4\n8 9\n10 12\n13 14\n15 19\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
