import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 7 6\n') == '2/5\n'
    assert solve('7 2 4\n') == '7/2\n'
    assert solve('1 1 1\n') == '1/1\n'
    assert solve('1 2 1\n') == '0/1\n'
    assert solve('1 2 2\n') == '1/2\n'
    assert solve('17708 35362 1558\n') == '328/655\n'
    assert solve('72657 93778 50943\n') == '38236/49351\n'
    assert solve('1000 7 3\n') == '143/1\n'
    assert solve('1000 11 20\n') == '1000/11\n'
    assert solve('100000 2 100000\n') == '50000/1\n'
    assert solve('99999 2 1\n') == '49999/1\n'
    assert solve('38133 49787 9840\n') == '3295/4302\n'
    assert solve('76730 91851 71438\n') == '49039/58703\n'
    assert solve('7487 17563 1102\n') == '107/251\n'
    assert solve('46084 75979 30535\n') == '11637/19186\n'
    assert solve('60489 34395 34632\n') == '20163/11465\n'
    assert solve('91245 43755 27191\n') == '6083/2917\n'
    assert solve('29842 2171 245\n') == '811/59\n'
    assert solve('44247 27883 24673\n') == '34667/21846\n'
    assert solve('89781 34400 19222\n') == '49972/19147\n'
    print('OK')

if __name__ == '__main__':
    main()
