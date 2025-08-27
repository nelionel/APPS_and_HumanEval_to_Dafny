import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == 'codeforces\n'
    assert solve('3\n') == 'ccoodeforces\n'
    assert solve('421654016\n') == 'ccccccccooooooooddddddddeeeeeeefffffffooooooorrrrrrrccccccceeeeeeesssssss\n'
    assert solve('10000000000000000\n') == 'ccccccccccccccccccccccccccccccccccccccccooooooooooooooooooooooooooooooooooooooooddddddddddddddddddddddddddddddddddddddddeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooorrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrcccccccccccccccccccccccccccccccccccccccceeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeesssssssssssssssssssssssssssssssssssssss\n'
    assert solve('5\n') == 'ccooddeforces\n'
    assert solve('6\n') == 'ccooddeforces\n'
    assert solve('7\n') == 'ccooddeforces\n'
    assert solve('8\n') == 'ccooddeforces\n'
    assert solve('16\n') == 'ccooddeeforces\n'
    assert solve('31\n') == 'ccooddeefforces\n'
    assert solve('64\n') == 'ccooddeeffoorces\n'
    assert solve('128\n') == 'ccooddeeffoorrces\n'
    assert solve('256\n') == 'ccooddeeffoorrcces\n'
    assert solve('512\n') == 'ccooddeeffoorrccees\n'
    assert solve('513\n') == 'ccooddeeffoorrcceess\n'
    assert solve('666666\n') == 'ccccooooddddeeeeffffoooorrrrcccceeeesss\n'
    assert solve('1537\n') == 'cccoooddeeffoorrcceess\n'
    assert solve('10000000000\n') == 'ccccccccccooooooooooddddddddddeeeeeeeeeeffffffffffoooooooooorrrrrrrrrrcccccccccceeeeeeeeeessssssssss\n'
    assert solve('10000000001\n') == 'cccccccccccooooooooooddddddddddeeeeeeeeeeffffffffffoooooooooorrrrrrrrrrcccccccccceeeeeeeeeessssssssss\n'
    assert solve('9728000000000\n') == 'ccccccccccccccccccccooooooooooooooooooooddddddddddddddddddddeeeeeeeeeeeeeeeeeeeeffffffffffffffffffffoooooooooooooooooooorrrrrrrrrrrrrrrrrrrrcccccccccccccccccccceeeeeeeeeeeeeeeeeeeesssssssssssssssssss\n'
    print('OK')

if __name__ == '__main__':
    main()
