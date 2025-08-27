import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 1 2\n') == '0.666666666667'
    assert solve('1 3 1 3\n') == '0.600000000000'
    assert solve('1 3 2 3\n') == '0.428571428571'
    assert solve('3 4 3 4\n') == '0.800000000000'
    assert solve('1 2 10 11\n') == '0.523809523810'
    assert solve('4 5 4 5\n') == '0.833333333333'
    assert solve('466 701 95 721\n') == '0.937693791148'
    assert solve('268 470 444 885\n') == '0.725614009325'
    assert solve('632 916 713 821\n') == '0.719292895126'
    assert solve('269 656 918 992\n') == '0.428937461623'
    assert solve('71 657 187 695\n') == '0.310488463257'
    assert solve('435 852 973 978\n') == '0.511844133157'
    assert solve('518 816 243 359\n') == '0.719734031025'
    assert solve('882 962 311 811\n') == '0.966386645447'
    assert solve('684 774 580 736\n') == '0.906051574446'
    assert solve('486 868 929 999\n') == '0.577723252958'
    assert solve('132 359 996 998\n') == '0.368154532345'
    assert solve('933 977 266 450\n') == '0.972879407907'
    assert solve('298 833 615 872\n') == '0.441270817024'
    assert solve('34 554 14 958\n') == '0.817324099167'
    print('OK')

if __name__ == '__main__':
    main()
