import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n-1 -1 1\n') == '3\n'
    assert solve('3 1\n-1 -1 1\n') == '1\n'
    assert solve('17 27\n257 320 676 1136 2068 2505 2639 4225 4951 5786 7677 7697 7851 8337 8429 8469 9343\n') == '81852\n'
    assert solve('12 28\n-6652 -6621 -6471 -5559 -5326 -4551 -4401 -4326 -3294 -1175 -1069 -43\n') == '49488\n'
    assert solve('4 1\n218 3441 4901 7601\n') == '15725\n'
    assert solve('1 1\n0\n') == '0\n'
    assert solve('1 1\n10000\n') == '-10000\n'
    assert solve('1 2\n-1\n') == '-1\n'
    assert solve('2 1\n0 1\n') == '1\n'
    assert solve('2 2\n-1 0\n') == '1\n'
    assert solve('5 6\n-3 -2 -1 5 6\n') == '15\n'
    assert solve('3 3\n-50 -10 30\n') == '70\n'
    assert solve('4 4\n-100 -90 -80 1\n') == '269\n'
    assert solve('4 3\n-3 -2 1 2\n') == '6\n'
    assert solve('6 4\n-6 -3 -2 1 2 3\n') == '15\n'
    assert solve('5 6\n-10 -9 -8 1 2\n') == '28\n'
    assert solve('1 2\n1\n') == '1\n'
    assert solve('2 2\n-1 3\n') == '2\n'
    assert solve('4 7\n-3 -2 1 6\n') == '10\n'
    assert solve('4 3\n-7 -6 1 5\n') == '17\n'
    print('OK')

if __name__ == '__main__':
    main()
