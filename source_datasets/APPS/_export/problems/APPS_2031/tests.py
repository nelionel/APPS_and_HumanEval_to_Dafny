import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10 20 10\n6\n1 1\n2 1\n2 2\n3 1\n3 2\n3 3\n') == '20\n10\n20\n10\n20\n10\n'
    assert solve('7\n1 2 1 3 1 2 1\n9\n2 1\n2 2\n3 1\n3 2\n3 3\n1 1\n7 1\n7 7\n7 4\n') == '2\n3\n2\n3\n2\n3\n1\n1\n3\n'
    assert solve('1\n1\n3\n1 1\n1 1\n1 1\n') == '1\n1\n1\n'
    assert solve('1\n1000000000\n1\n1 1\n') == '1000000000\n'
    assert solve('2\n1 10\n3\n2 2\n2 1\n1 1\n') == '10\n1\n10\n'
    assert solve('2\n3922 3922\n3\n2 2\n2 1\n1 1\n') == '3922\n3922\n3922\n'
    assert solve('2\n392222 322\n3\n2 2\n2 1\n1 1\n') == '322\n392222\n392222\n'
    assert solve('5\n3 1 4 1 2\n15\n5 5\n5 4\n5 3\n5 2\n5 1\n4 4\n4 3\n4 2\n4 1\n3 3\n3 2\n3 1\n2 2\n2 1\n1 1\n') == '2\n1\n4\n1\n3\n2\n4\n1\n3\n2\n4\n3\n4\n3\n4\n'
    print('OK')

if __name__ == '__main__':
    main()
