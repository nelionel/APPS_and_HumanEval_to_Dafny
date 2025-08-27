import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 2\n1 1 1\n') == '3\n'
    assert solve('4 2 3\n1 2 4 8\n') == '79\n'
    assert solve('2 1 2\n12 9\n') == '30\n'
    assert solve('2 1 2\n12 7\n') == '31\n'
    assert solve('3 1 3\n3 2 0\n') == '11\n'
    assert solve('5 10 8\n1000000000 1000000000 1000000000 1000000000 1000000000\n') == '1073741825000000000\n'
    assert solve('1 2 3\n612635770\n') == '5513721930\n'
    assert solve('3 2 5\n0 2 3\n') == '75\n'
    assert solve('2 1 8\n18 17\n') == '154\n'
    assert solve('5 10 8\n0 0 0 0 0\n') == '0\n'
    assert solve('1 1 2\n1\n') == '2\n'
    assert solve('1 1 2\n0\n') == '0\n'
    assert solve('3 2 6\n724148075 828984987 810015532\n') == '29996605423\n'
    assert solve('3 1 2\n17 18 4\n') == '54\n'
    assert solve('3 1 2\n4 17 18\n') == '54\n'
    assert solve('2 2 2\n60 59\n') == '252\n'
    assert solve('2 2 2\n9 10\n') == '46\n'
    assert solve('3 1 2\n10 12 5\n') == '31\n'
    assert solve('3 1 2\n20 17 8\n') == '62\n'
    assert solve('3 1 2\n5 12 10\n') == '31\n'
    print('OK')

if __name__ == '__main__':
    main()
