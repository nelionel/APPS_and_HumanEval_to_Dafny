import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 300\n3 100\n4 150\n4 80\n2 90\n2 300\n') == '2\n2\n3 4\n'
    assert solve('2 100\n1 787\n2 788\n') == '0\n0\n\n'
    assert solve('2 100\n2 42\n2 58\n') == '2\n2\n1 2\n'
    assert solve('1 1\n1 1\n') == '1\n1\n1\n'
    assert solve('10 481\n4 25\n3 85\n6 96\n6 13\n1 9\n4 27\n2 7\n3 42\n9 66\n9 70\n') == '4\n4\n4 1 6 9\n'
    assert solve('1 1000000000\n1 10000\n') == '1\n1\n1\n'
    assert solve('1 1\n1 10000\n') == '0\n0\n\n'
    assert solve('5 66\n2 64\n4 91\n5 91\n1 79\n3 85\n') == '1\n1\n1\n'
    assert solve('1 1000000000\n1 1\n') == '1\n1\n1\n'
    assert solve('5 100\n1 10\n1 10\n1 10\n1 10\n1 10\n') == '1\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
