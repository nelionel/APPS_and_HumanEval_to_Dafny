import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 1\n10 15\n6 1\n') == '27\n'
    assert solve('3 0 3\n10 8\n7 11\n5 2\n') == '26\n'
    assert solve('1 0 0\n2 1\n') == '1\n'
    assert solve('1 0 200000\n1 2\n') == '2\n'
    assert solve('7 5 7\n29 25\n84 28\n34 34\n14 76\n85 9\n40 57\n99 88\n') == '3533\n'
    assert solve('7 6 7\n11 75\n61 90\n22 14\n100 36\n29 48\n69 52\n16 3\n') == '6720\n'
    assert solve('7 8 7\n88 29\n30 44\n14 1\n83 95\n73 88\n10 42\n29 26\n') == '22840\n'
    assert solve('12 7 7\n78 189\n614 271\n981 510\n37 762\n803 106\n78 369\n787 54\n768 159\n238 111\n107 54\n207 72\n485 593\n') == '130952\n'
    assert solve('12 20 4\n852 935\n583 820\n969 197\n219 918\n547 842\n615 163\n704 377\n326 482\n183 833\n884 994\n886 581\n909 450\n') == '1016078777\n'
    assert solve('2 13 2\n208637 682633\n393097 724045\n') == '3220933257\n'
    assert solve('1 0 200000\n42 1\n') == '42\n'
    assert solve('1 6 200000\n42 1\n') == '2688\n'
    assert solve('1 0 200000\n1 42\n') == '42\n'
    assert solve('1 6 200000\n1 42\n') == '64\n'
    assert solve('3 1 1\n10 9\n8 6\n7 5\n') == '31\n'
    assert solve('1 1 0\n10 1\n') == '1\n'
    assert solve('1 1 0\n3 4\n') == '4\n'
    assert solve('3 20 0\n1 5\n5 1\n5 1\n') == '7\n'
    assert solve('2 5 1\n10 1\n20 20\n') == '641\n'
    assert solve('3 20 0\n3 2\n4 3\n5 4\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
