import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 5\n2 6\n3 7\n') == '1 2 3 \n'
    assert solve('10\n1 2\n1 3\n1 5\n') == '2 3 5 \n'
    assert solve('6\n1 3\n2 2\n2 2\n') == '2 2 2 \n'
    assert solve('55\n1 1000000\n40 50\n10 200\n') == '5 40 10 \n'
    assert solve('3\n1 1\n1 1\n1 1\n') == '1 1 1 \n'
    assert solve('3\n1 1000000\n1 1000000\n1 1000000\n') == '1 1 1 \n'
    assert solve('1000\n100 400\n300 500\n400 1200\n') == '300 300 400 \n'
    assert solve('3000000\n1 1000000\n1 1000000\n1 1000000\n') == '1000000 1000000 1000000 \n'
    assert solve('11\n3 5\n3 5\n3 5\n') == '5 3 3 \n'
    assert solve('12\n3 5\n3 5\n3 5\n') == '5 4 3 \n'
    assert solve('13\n3 5\n3 5\n3 5\n') == '5 5 3 \n'
    assert solve('3000000\n1000000 1000000\n1000000 1000000\n1000000 1000000\n') == '1000000 1000000 1000000 \n'
    assert solve('50\n1 100\n1 100\n1 100\n') == '48 1 1 \n'
    assert solve('1279\n123 670\n237 614\n846 923\n') == '196 237 846 \n'
    assert solve('1589\n213 861\n5 96\n506 634\n') == '861 96 632 \n'
    assert solve('2115\n987 987\n112 483\n437 959\n') == '987 483 645 \n'
    assert solve('641\n251 960\n34 370\n149 149\n') == '458 34 149 \n'
    assert solve('1655\n539 539\n10 425\n605 895\n') == '539 425 691 \n'
    assert solve('1477\n210 336\n410 837\n448 878\n') == '336 693 448 \n'
    assert solve('1707\n149 914\n190 422\n898 899\n') == '619 190 898 \n'
    print('OK')

if __name__ == '__main__':
    main()
