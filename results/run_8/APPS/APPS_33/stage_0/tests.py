import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 0 3 3 5 21\n') == '3\n'
    assert solve('2 4 3 0 6 17\n') == '2\n'
    assert solve('2 0 4 2 -39 -37\n') == '0\n'
    assert solve('1 9 3 11 49 109\n') == '20\n'
    assert solve('3 81 5 72 -1761 501\n') == '28\n'
    assert solve('8 -89 20 67 8771 35222\n') == '661\n'
    assert solve('1 -221 894 86403 -687111 141371\n') == '62\n'
    assert solve('1 -1074 271 17741 -2062230 1866217\n') == '6821\n'
    assert solve('3 2408 819 119198 -8585197 7878219\n') == '9474\n'
    assert solve('1 341 8581 3946733 -59420141 33253737\n') == '3416\n'
    assert solve('1 10497 19135 2995296 -301164547 -180830773\n') == '0\n'
    assert solve('8 40306 2753 1809818 254464419 340812028\n') == '3921\n'
    assert solve('2 21697 9076 1042855 -319348358 236269755\n') == '25918\n'
    assert solve('4 2963 394 577593 125523962 628140505\n') == '637839\n'
    assert solve('75 61736 200 200511 160330870 609945842\n') == '749358\n'
    assert solve('34 64314 836 5976 591751179 605203191\n') == '946\n'
    assert solve('1 30929 25249 95822203 -1076436442 705164517\n') == '24134\n'
    assert solve('3 -1208 459 933808 603490653 734283665\n') == '284952\n'
    assert solve('1 35769 16801 47397023 -82531776 1860450454\n') == '107914\n'
    assert solve('1 -3078 36929 51253687 -754589746 -53412627\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
