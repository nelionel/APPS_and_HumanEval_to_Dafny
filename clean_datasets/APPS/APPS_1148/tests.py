import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 4 2 3 3\n') == '12\n'
    assert solve('3\n5 5 5\n') == '15\n'
    assert solve('6\n10 10 10 1 10 10\n') == '11\n'
    assert solve('1\n167959139\n') == '167959139\n'
    assert solve('10\n896619242 805194919 844752453 848347723 816995848 856813612 805194919 833406689 816255448 805194919\n') == '8051949194\n'
    assert solve('2\n2 3\n') == '5\n'
    assert solve('2\n10 10\n') == '20\n'
    assert solve('2\n1111 1110\n') == '2221\n'
    assert solve('3\n100 101 100\n') == '301\n'
    assert solve('3\n100 100 101\n') == '301\n'
    assert solve('3\n101 100 100\n') == '301\n'
    assert solve('4\n2 3 2 2\n') == '9\n'
    assert solve('4\n1 1 1 1\n') == '4\n'
    assert solve('4\n100 100 100 101\n') == '401\n'
    assert solve('4\n101 100 100 101\n') == '402\n'
    assert solve('4\n100 101 101 100\n') == '402\n'
    assert solve('4\n200 201 200 201\n') == '801\n'
    assert solve('4\n201 200 201 200\n') == '801\n'
    assert solve('4\n300 302 302 300\n') == '1202\n'
    assert solve('8\n5 4 3 2 1 1 1 1\n') == '12\n'
    print('OK')

if __name__ == '__main__':
    main()
