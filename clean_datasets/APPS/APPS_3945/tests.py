import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n1 2 1\n2 1 2\n') == '2 2 2 \n2 2 2 \n'
    assert solve('2 2\n1 2\n3 4\n') == '2 3 \n3 2 \n'
    assert solve('1 1\n1543\n') == '1 \n'
    assert solve('2 1\n179\n1329\n') == '2 \n2 \n'
    assert solve('1 2\n66 699\n') == '2 2 \n'
    assert solve('2 2\n2 2\n2 2\n') == '1 1 \n1 1 \n'
    assert solve('2 2\n1 1000000000\n1 1000000000\n') == '2 2 \n2 2 \n'
    assert solve('1 4\n1 5 4 3\n') == '4 4 4 4 \n'
    assert solve('3 1\n1\n7\n9\n') == '3 \n3 \n3 \n'
    assert solve('2 1\n179\n179\n') == '1 \n1 \n'
    assert solve('1 2\n57 57\n') == '1 1 \n'
    assert solve('2 2\n1 2\n3 1\n') == '2 2 \n2 2 \n'
    assert solve('2 2\n1 1\n1 2\n') == '1 2 \n2 2 \n'
    assert solve('2 2\n17 56\n12 8\n') == '3 2 \n3 2 \n'
    assert solve('2 2\n351 910\n958 555\n') == '2 2 \n2 2 \n'
    assert solve('2 2\n955933963 48131784\n834485410 137462264\n') == '2 2 \n3 3 \n'
    assert solve('2 2\n1 2\n2 1\n') == '2 2 \n2 2 \n'
    assert solve('2 2\n1 2\n2 1\n') == '2 2 \n2 2 \n'
    assert solve('2 2\n1 1\n1 1\n') == '1 1 \n1 1 \n'
    assert solve('2 2\n1 1\n1 2\n') == '1 2 \n2 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
