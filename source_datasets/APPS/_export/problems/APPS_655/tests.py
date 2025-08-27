import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 3\n') == 'White'
    assert solve('5\n3 5\n') == 'Black'
    assert solve('2\n2 2\n') == 'Black'
    assert solve('1000000000000000000\n1000000000000000000 1000000000000000000\n') == 'Black'
    assert solve('1000000000000000000\n1 1\n') == 'White'
    assert solve('2\n1 1\n') == 'White'
    assert solve('1234567890123456\n1234567889969697 153760\n') == 'White'
    assert solve('12000000000000\n123056 11999999876946\n') == 'Black'
    assert solve('839105509657869903\n591153401407154876 258754952987011519\n') == 'Black'
    assert solve('778753534913338583\n547836868672081726 265708022656451521\n') == 'Black'
    assert solve('521427324217141769\n375108452493312817 366738689404083861\n') == 'Black'
    assert solve('1000000000000000\n208171971446456 791828028553545\n') == 'White'
    assert solve('719386363530333627\n620916440917452264 265151985453132665\n') == 'Black'
    assert solve('57719663734394834\n53160177030140966 26258927428764347\n') == 'Black'
    assert solve('835610886713350713\n31708329050069500 231857821534629883\n') == 'White'
    assert solve('17289468142098094\n4438423217327361 4850647042283952\n') == 'White'
    assert solve('562949953421312\n259798251531825 508175017145903\n') == 'Black'
    assert solve('9007199254740992\n7977679390099527 3015199451140672\n') == 'Black'
    assert solve('982837494536444311\n471939396014493192 262488194864680421\n') == 'White'
    assert solve('878602530892252875\n583753601575252768 851813862933314387\n') == 'Black'
    print('OK')

if __name__ == '__main__':
    main()
