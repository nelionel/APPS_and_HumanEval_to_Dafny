import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 7 -7 3 -1 -3\n') == '1\n6\n'
    assert solve('8\n1 -1 1 2 -1 -2 3 -3\n') == '3\n2 4 2\n'
    assert solve('6\n2 5 -5 5 -5 -2\n') == '-1\n'
    assert solve('3\n-8 1 1\n') == '-1\n'
    assert solve('4\n1 -1 2 3\n') == '-1\n'
    assert solve('1\n-7\n') == '-1\n'
    assert solve('2\n-3 5\n') == '-1\n'
    assert solve('2\n100000 -100000\n') == '1\n2\n'
    assert solve('20\n384933 946658 407136 242739 -242739 -407136 -946658 -384933 384933 -384933 319281 407136 804861 -407136 415987 946658 -946658 -415987 -804861 -319281\n') == '3\n8 2 10\n'
    assert solve('4\n1 -1 -3 5\n') == '-1\n'
    assert solve('4\n1 -3 5 -1\n') == '-1\n'
    assert solve('2\n-4 4\n') == '-1\n'
    assert solve('4\n1 -1 -4 4\n') == '-1\n'
    assert solve('4\n1 -4 4 -1\n') == '-1\n'
    assert solve('6\n1 -1 2 1 -1 -2\n') == '2\n2 4\n'
    assert solve('3\n1 1 -1\n') == '-1\n'
    assert solve('4\n1 2 -2 -2\n') == '-1\n'
    assert solve('4\n2 3 -1 -4\n') == '-1\n'
    assert solve('2\n1 -3\n') == '-1\n'
    assert solve('4\n1 2 -1 -1\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
