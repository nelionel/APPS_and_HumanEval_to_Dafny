import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 10\n01000\n') == '11\n'
    assert solve('5 10 1\n01000\n') == '2\n'
    assert solve('7 2 3\n1111111\n') == '0\n'
    assert solve('1 60754033 959739508\n0\n') == '959739508\n'
    assert solve('1 431963980 493041212\n1\n') == '0\n'
    assert solve('1 314253869 261764879\n0\n') == '261764879\n'
    assert solve('1 491511050 399084767\n1\n') == '0\n'
    assert solve('2 163093925 214567542\n00\n') == '214567542\n'
    assert solve('2 340351106 646854722\n10\n') == '646854722\n'
    assert solve('2 222640995 489207317\n01\n') == '489207317\n'
    assert solve('2 399898176 552898277\n11\n') == '0\n'
    assert solve('2 690218164 577155357\n00\n') == '577155357\n'
    assert solve('2 827538051 754412538\n10\n') == '754412538\n'
    assert solve('2 636702427 259825230\n01\n') == '259825230\n'
    assert solve('2 108926899 102177825\n11\n') == '0\n'
    assert solve('3 368381052 440077270\n000\n') == '440077270\n'
    assert solve('3 505700940 617334451\n100\n') == '617334451\n'
    assert solve('3 499624340 643020827\n010\n') == '1142645167\n'
    assert solve('3 75308005 971848814\n110\n') == '971848814\n'
    assert solve('3 212627893 854138703\n001\n') == '854138703\n'
    print('OK')

if __name__ == '__main__':
    main()
