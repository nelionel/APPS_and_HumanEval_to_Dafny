import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 1\n1 2\n') == '8'
    assert solve('4 3\n9 2\n0 1\n') == '1'
    assert solve('41 2\n1 1\n67 2\n') == '0'
    assert solve('87 2\n10 2\n76 1\n') == '4'
    assert solve('94 3\n71 3\n12 2\n') == '17'
    assert solve('30 2\n88 1\n2 2\n') == '0'
    assert solve('8 2\n29 1\n23 2\n') == '0'
    assert solve('85 3\n47 1\n92 3\n') == '0'
    assert solve('34 5\n82 2\n52 5\n') == '1'
    assert solve('19 7\n14 7\n28 3\n') == '5'
    assert solve('43 10\n72 7\n49 1\n') == '0'
    assert solve('94 30\n83 11\n85 27\n') == '391'
    assert solve('19 50\n36 15\n90 16\n') == '1168'
    assert solve('29 100\n30 51\n28 92\n') == '5021'
    assert solve('71 100\n56 44\n12 85\n') == '5053'
    assert solve('80 7\n17 4\n96 3\n') == '3'
    assert solve('6 10\n12 5\n86 4\n') == '6'
    assert solve('94 80\n44 14\n26 7\n') == '3264'
    assert solve('24 62\n24 27\n48 13\n') == '1905'
    assert solve('98 68\n94 39\n69 19\n') == '2281'
    print('OK')

if __name__ == '__main__':
    main()
