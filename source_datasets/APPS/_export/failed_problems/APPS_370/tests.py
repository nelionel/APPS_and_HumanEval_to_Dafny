import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n-1 2\n') == '3\n7 4\n2 10\n-1 2\n'
    assert solve('4600\n52 149\n') == '-1\n'
    assert solve('4\n9 9\n') == '5\n1 3\n4 2\n4 6\n6 8\n9 9\n'
    assert solve('9943\n-97653 -1777\n') == '10\n'
    assert solve('411603622\n-1675 797\n') == '2\n'
    assert solve('169842662\n42126 4592\n') == '2\n'
    assert solve('64860\n-46171 -65442\n') == '-1\n'
    assert solve('31399\n-23985 -64005\n') == '4\n'
    assert solve('72515\n-1684 -2028\n') == '2\n'
    assert solve('55545\n6440 3414\n') == '2\n'
    assert solve('12\n-3387 14\n') == '-1\n'
    assert solve('25\n360 440\n') == '32\n'
    assert solve('137273866\n-75883 -100000\n') == '-1\n'
    assert solve('162957408\n69008 -80583\n') == '-1\n'
    assert solve('12896\n-7245 99955\n') == '9\n'
    assert solve('89389\n91529 73854\n') == '3\n'
    assert solve('49929\n26391 -29574\n') == '3\n'
    assert solve('36023\n45523 20312\n') == '3\n'
    assert solve('12\n1 20285\n') == '1691\n'
    assert solve('59620\n-36256 82984\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
