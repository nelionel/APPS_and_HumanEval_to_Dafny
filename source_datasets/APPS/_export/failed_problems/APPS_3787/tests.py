import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3 2\n') == '2 4 1 5 3\n'
    assert solve('7 7 1\n') == '1 2 3 4 5 6 7\n'
    assert solve('300000 300000 300000\n') == '-1\n'
    assert solve('100000 1 100000\n') == '100000 1 100000\n'
    assert solve('12475 917 6727\n') == '12475 917 6727\n'
    assert solve('143766 3908 5617\n') == '143766 3908 5617\n'
    assert solve('4215 367 89\n') == '4215 367 89\n'
    assert solve('267187 267187 1\n') == '267187 267187 1\n'
    assert solve('2 2 1\n') == '2 2 1\n'
    assert solve('2 1 2\n') == '2 1 2\n'
    assert solve('130620 2 67832\n') == '130620 2 67832\n'
    assert solve('161101 90817 3\n') == '161101 90817 3\n'
    assert solve('273409 100000 100000\n') == '273409 100000 100000\n'
    assert solve('280218 38759 89018\n') == '280218 38759 89018\n'
    assert solve('300000 150000 150001\n') == '300000 150000 150001\n'
    assert solve('239359 128782 90876\n') == '239359 128782 90876\n'
    assert solve('215725 10 200000\n') == '215725 10 200000\n'
    assert solve('72982 1000 1000\n') == '72982 1000 1000\n'
    assert solve('281993 189081 79098\n') == '281993 189081 79098\n'
    assert solve('3902 287 38\n') == '3902 287 38\n'
    print('OK')

if __name__ == '__main__':
    main()
