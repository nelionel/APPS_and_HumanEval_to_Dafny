import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n3\n') == '1\n'
    assert solve('0 -1\n2\n') == '1000000006\n'
    assert solve('-9 -11\n12345\n') == '1000000005\n'
    assert solve('0 0\n1000000000\n') == '0\n'
    assert solve('-1000000000 1000000000\n2000000000\n') == '1000000000\n'
    assert solve('-12345678 12345678\n1912345678\n') == '12345678\n'
    assert solve('728374857 678374857\n1928374839\n') == '950000007\n'
    assert solve('278374837 992837483\n1000000000\n') == '721625170\n'
    assert solve('-693849384 502938493\n982838498\n') == '502938493\n'
    assert solve('-783928374 983738273\n992837483\n') == '16261734\n'
    assert solve('-872837483 -682738473\n999999999\n') == '190099010\n'
    assert solve('-892837483 -998273847\n999283948\n') == '892837483\n'
    assert solve('-283938494 738473848\n1999999999\n') == '716061513\n'
    assert solve('-278374857 819283838\n1\n') == '721625150\n'
    assert solve('-1000000000 123456789\n1\n') == '7\n'
    assert solve('-529529529 -524524524\n2\n') == '475475483\n'
    assert solve('1 2\n2000000000\n') == '2\n'
    assert solve('-1 -2\n2000000000\n') == '1000000005\n'
    assert solve('1 2\n1999999999\n') == '1\n'
    assert solve('1 2\n1999999998\n') == '1000000006\n'
    print('OK')

if __name__ == '__main__':
    main()
