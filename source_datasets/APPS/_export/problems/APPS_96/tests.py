import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11 3\n') == '5\n'
    assert solve('11 6\n') == '4\n'
    assert solve('20 20\n') == '1\n'
    assert solve('14 5\n') == '6\n'
    assert solve('1000000 100\n') == '31248\n'
    assert solve('1 1\n') == '1\n'
    assert solve('2 1\n') == '2\n'
    assert solve('100 4\n') == '48\n'
    assert solve('502333439 2047\n') == '490559\n'
    assert solve('773014587697599 31\n') == '48313411731099\n'
    assert solve('946338791423 262143\n') == '7219991\n'
    assert solve('1000000000 4\n') == '499999998\n'
    assert solve('13 2\n') == '12\n'
    assert solve('1073741821 2\n') == '1073741820\n'
    assert solve('1000000000 100\n') == '31249998\n'
    assert solve('1000000000 1000000000\n') == '1\n'
    assert solve('766540997167959122 63301807306884502\n') == '40\n'
    assert solve('767367244641009842 196001098285659518\n') == '8\n'
    assert solve('768193483524125970 149607803130614508\n') == '10\n'
    assert solve('766540997167959122 81305011918141103\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
