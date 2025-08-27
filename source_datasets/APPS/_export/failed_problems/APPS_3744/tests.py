import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 2\n1 3 4 5 2\n5 3 2 1 4\n') == '18\n3 4 \n1 5 \n'
    assert solve('4 2 2\n10 8 8 3\n10 7 9 4\n') == '31\n1 2 \n3 4 \n'
    assert solve('5 3 1\n5 2 5 1 7\n6 3 1 6 3\n') == '23\n1 3 5 \n4 \n'
    assert solve('2 1 1\n100 101\n1 100\n') == '200\n1 \n2 \n'
    assert solve('4 1 1\n100 100 1 50\n100 100 50 1\n') == '200\n1 \n2 \n'
    assert solve('2 1 1\n3 2\n3 2\n') == '5\n1 \n2 \n'
    assert solve('2 1 1\n9 6\n3 10\n') == '19\n1 \n2 \n'
    assert solve('2 1 1\n1 17\n5 20\n') == '22\n2 \n1 \n'
    assert solve('3 1 1\n5 4 2\n1 5 2\n') == '10\n1 \n2 \n'
    assert solve('3 1 1\n10 5 5\n9 1 4\n') == '14\n1 \n3 \n'
    assert solve('3 1 1\n17 6 2\n2 19 19\n') == '36\n1 \n2 \n'
    assert solve('4 1 2\n4 2 4 5\n3 2 5 3\n') == '13\n4 \n1 3 \n'
    assert solve('4 1 2\n8 7 8 6\n4 5 10 9\n') == '27\n1 \n3 4 \n'
    assert solve('4 1 3\n6 15 3 9\n2 5 6 8\n') == '31\n2 \n1 3 4 \n'
    assert solve('5 1 1\n3 2 5 5 1\n3 1 5 4 2\n') == '10\n4 \n3 \n'
    assert solve('5 2 1\n9 10 1 7 10\n6 10 8 6 3\n') == '29\n1 5 \n2 \n'
    assert solve('5 2 3\n10 4 19 8 18\n6 16 11 15 3\n') == '74\n3 5 \n1 2 4 \n'
    assert solve('6 2 1\n4 3 4 3 3 2\n4 4 3 5 3 5\n') == '13\n1 3 \n4 \n'
    assert solve('6 1 4\n7 9 3 5 9 2\n10 9 10 10 10 1\n') == '49\n2 \n1 3 4 5 \n'
    assert solve('6 3 3\n15 12 12 19 1 7\n7 2 20 10 4 12\n') == '82\n1 2 4 \n3 5 6 \n'
    print('OK')

if __name__ == '__main__':
    main()
