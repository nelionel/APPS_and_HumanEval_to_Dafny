import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1.200000\n') == '3 2\n'
    assert solve('2.572479\n') == '10 3\n'
    assert solve('4.024922\n') == '9 9\n'
    assert solve('0.447214\n') == '1 1\n'
    assert solve('0.493197\n') == '1 3\n'
    assert solve('0.496139\n') == '1 4\n'
    assert solve('0.498273\n') == '1 6\n'
    assert solve('0.499026\n') == '1 8\n'
    assert solve('0.499230\n') == '1 9\n'
    assert solve('0.499376\n') == '1 10\n'
    assert solve('0.832050\n') == '3 1\n'
    assert solve('0.894427\n') == '4 1\n'
    assert solve('0.948683\n') == '6 1\n'
    assert solve('0.976187\n') == '9 1\n'
    assert solve('0.986394\n') == '2 6\n'
    assert solve('0.989949\n') == '2 7\n'
    assert solve('0.993884\n') == '2 9\n'
    assert solve('1.404494\n') == '3 4\n'
    assert solve('1.483405\n') == '3 10\n'
    assert solve('1.561738\n') == '5 2\n'
    print('OK')

if __name__ == '__main__':
    main()
