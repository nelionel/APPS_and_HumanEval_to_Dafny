import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n2 3 2 3\n') == '160\n'
    assert solve('5 2\n1 2 3 4 5\n') == '645\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('1 1\n1000000000\n') == '1000000000\n'
    assert solve('2 1\n6042 8885\n') == '29854\n'
    assert solve('2 2\n8224 8138\n') == '16362\n'
    assert solve('3 1\n2403 4573 3678\n') == '31962\n'
    assert solve('3 2\n1880 3827 5158\n') == '54325\n'
    assert solve('3 3\n4062 8888 5423\n') == '18373\n'
    assert solve('4 1\n1867 5670 374 4815\n') == '50904\n'
    assert solve('4 2\n4049 2220 6447 3695\n') == '262576\n'
    assert solve('4 3\n3526 1473 9416 2974\n') == '156501\n'
    assert solve('4 4\n9900 6535 5489 1853\n') == '23777\n'
    assert solve('5 1\n6740 1359 1663 8074 5686\n') == '117610\n'
    assert solve('5 2\n3113 612 440 2761 6970\n') == '597528\n'
    assert solve('5 3\n9887 7162 3409 8937 3662\n') == '1619793\n'
    assert solve('5 4\n9364 2224 2185 920 7650\n') == '312802\n'
    assert solve('5 5\n1546 1477 962 7095 8934\n') == '20014\n'
    assert solve('6 1\n3100 7048 8360 9845 7229 5331\n') == '245478\n'
    assert solve('6 2\n2578 6301 8624 6020 8513 9486\n') == '4401332\n'
    print('OK')

if __name__ == '__main__':
    main()
