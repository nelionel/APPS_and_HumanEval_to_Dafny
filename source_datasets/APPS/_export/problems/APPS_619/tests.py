import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4 3\n') == '3 1\n'
    assert solve('6 8 2\n') == '7 0\n'
    assert solve('5673 9835 437\n') == '35 8\n'
    assert solve('0 0 1\n') == '0 0\n'
    assert solve('0 1 1\n') == '1 0\n'
    assert solve('1 0 1\n') == '1 0\n'
    assert solve('13240 34544 3\n') == '15928 1\n'
    assert solve('132940 345844 5\n') == '95756 0\n'
    assert solve('108342 203845 62321\n') == '5 16300\n'
    assert solve('2778787205 1763925790 48326734\n') == '93 0\n'
    assert solve('44649078746 130022042506 981298434\n') == '178 490649216\n'
    assert solve('582426543750017 789023129080207 4395672028302\n') == '312 2197836014149\n'
    assert solve('999999999999999997 999999999999999998 5\n') == '399999999999999999 2\n'
    assert solve('1000000000000000000 999999999999999999 3\n') == '666666666666666666 0\n'
    assert solve('134029398338212 91233423429341 31803121312\n') == '7083 9731614787\n'
    assert solve('9 7 5\n') == '3 1\n'
    assert solve('13 18 10\n') == '3 2\n'
    assert solve('36 23 8\n') == '7 1\n'
    assert solve('36 53 17\n') == '5 0\n'
    assert solve('24 66 13\n') == '6 0\n'
    print('OK')

if __name__ == '__main__':
    main()
