import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 2 10\n1 3 4 3 3\n') == '3\n'
    assert solve('4\n1 10 2 10\n2 4 2 2\n') == '10\n'
    assert solve('7\n1 1 1 1 1 1 1\n2 2 2 3 6 7 6\n') == '2\n'
    assert solve('10\n6 9 1 1 1 10 2 4 9 6\n5 3 4 2 6 8 9 1 10 7\n') == '4\n'
    assert solve('10\n9 19 19 1 3 9 1 12 10 8\n7 1 6 3 4 8 5 10 2 9\n') == '1\n'
    assert solve('1\n12\n1\n') == '12\n'
    assert solve('2\n62 49\n1 2\n') == '111\n'
    assert solve('2\n21 28\n2 1\n') == '21\n'
    assert solve('3\n80 6 67\n1 2 3\n') == '153\n'
    assert solve('3\n15 52 14\n1 3 2\n') == '29\n'
    assert solve('3\n17 34 88\n2 1 3\n') == '105\n'
    assert solve('3\n30 98 37\n2 3 1\n') == '30\n'
    assert solve('3\n40 26 88\n3 1 2\n') == '26\n'
    assert solve('3\n76 74 84\n3 2 1\n') == '150\n'
    assert solve('4\n97 27 70 99\n1 2 3 4\n') == '293\n'
    assert solve('4\n99 71 47 82\n1 3 4 2\n') == '146\n'
    assert solve('4\n4 95 20 62\n2 1 4 3\n') == '24\n'
    assert solve('4\n90 5 66 84\n3 1 2 4\n') == '89\n'
    assert solve('4\n2 58 52 89\n3 1 4 2\n') == '2\n'
    assert solve('4\n37 86 1 88\n4 2 1 3\n') == '87\n'
    print('OK')

if __name__ == '__main__':
    main()
