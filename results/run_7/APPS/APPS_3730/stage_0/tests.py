import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n7 2 3 1 5 6\n') == '5\n'
    assert solve('10\n424238336 649760493 681692778 714636916 719885387 804289384 846930887 957747794 596516650 189641422\n') == '9\n'
    assert solve('50\n804289384 846930887 681692778 714636916 957747794 424238336 719885387 649760493 596516650 189641422 25202363 350490028 783368691 102520060 44897764 967513927 365180541 540383427 304089173 303455737 35005212 521595369 294702568 726956430 336465783 861021531 59961394 89018457 101513930 125898168 131176230 145174068 233665124 278722863 315634023 369133070 468703136 628175012 635723059 653377374 656478043 801979803 859484422 914544920 608413785 756898538 734575199 973594325 149798316 38664371\n') == '19\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n1000000000 1000000000\n') == '2\n'
    assert solve('5\n1 2 3 4 1\n') == '5\n'
    assert solve('10\n1 2 3 4 5 5 6 7 8 9\n') == '6\n'
    assert solve('5\n1 1 1 1 1\n') == '2\n'
    assert solve('5\n1 1 2 3 4\n') == '5\n'
    assert solve('5\n1 2 3 1 6\n') == '5\n'
    assert solve('1\n42\n') == '1\n'
    assert solve('5\n1 2 42 3 4\n') == '4\n'
    assert solve('5\n1 5 9 6 10\n') == '4\n'
    assert solve('5\n5 2 3 4 5\n') == '5\n'
    assert solve('3\n2 1 3\n') == '3\n'
    assert solve('5\n1 2 3 3 4\n') == '4\n'
    assert solve('8\n1 2 3 4 1 5 6 7\n') == '5\n'
    assert solve('1\n3\n') == '1\n'
    assert solve('3\n5 1 2\n') == '3\n'
    assert solve('4\n1 4 3 4\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
