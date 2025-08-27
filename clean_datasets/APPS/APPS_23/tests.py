import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('123\n222\n') == '213\n'
    assert solve('3921\n10000\n') == '9321\n'
    assert solve('4940\n5000\n') == '4940\n'
    assert solve('23923472834\n23589234723\n') == '23498743322\n'
    assert solve('102391019\n491010301\n') == '399211100\n'
    assert solve('123456789123456789\n276193619183618162\n') == '276193618987554432\n'
    assert solve('1000000000000000000\n1000000000000000000\n') == '1000000000000000000\n'
    assert solve('1\n1000000000000000000\n') == '1\n'
    assert solve('999999999999999999\n1000000000000000000\n') == '999999999999999999\n'
    assert solve('2475345634895\n3455834583479\n') == '3455834579642\n'
    assert solve('15778899\n98715689\n') == '98598771\n'
    assert solve('4555\n5454\n') == '4555\n'
    assert solve('122112\n221112\n') == '221112\n'
    assert solve('199999999999991\n191000000000000\n') == '119999999999999\n'
    assert solve('13\n31\n') == '31\n'
    assert solve('212\n211\n') == '122\n'
    assert solve('222234\n322223\n') == '243222\n'
    assert solve('123456789\n987654311\n') == '987654231\n'
    assert solve('20123\n21022\n') == '20321\n'
    assert solve('10101\n11000\n') == '10110\n'
    print('OK')

if __name__ == '__main__':
    main()
