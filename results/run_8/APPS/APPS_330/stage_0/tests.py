import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 6\n') == '5\n'
    assert solve('3 4\n') == '-1\n'
    assert solve('2 2\n') == '-1\n'
    assert solve('5 50\n') == '49\n'
    assert solve('944192806 944193066\n') == '944192807\n'
    assert solve('1000000000 1000000000\n') == '-1\n'
    assert solve('2 1000000000\n') == '999999999\n'
    assert solve('28788 944193066\n') == '944192833\n'
    assert solve('49 52\n') == '-1\n'
    assert solve('698964997 734575900\n') == '734575871\n'
    assert solve('287894773 723316271\n') == '723316207\n'
    assert solve('171837140 733094070\n') == '733094069\n'
    assert solve('37839169 350746807\n') == '350746727\n'
    assert solve('125764821 234689174\n') == '234689137\n'
    assert solve('413598841 430509920\n') == '430509917\n'
    assert solve('145320418 592508508\n') == '592508479\n'
    assert solve('155098216 476450875\n') == '476450861\n'
    assert solve('459843315 950327842\n') == '950327831\n'
    assert solve('469621113 834270209\n') == '834270209\n'
    assert solve('13179877 557546766\n') == '557546753\n'
    print('OK')

if __name__ == '__main__':
    main()
