import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '6\n'
    assert solve('4 2\n') == '0\n'
    assert solve('1 2\n') == '3\n'
    assert solve('4 11\n') == '433239206\n'
    assert solve('5 100\n') == '345449482\n'
    assert solve('5444 31525\n') == '637906839\n'
    assert solve('60282 92611\n') == '814908070\n'
    assert solve('62600 39199\n') == '366778414\n'
    assert solve('14095 86011\n') == '656508583\n'
    assert solve('78606 36436\n') == '657976765\n'
    assert solve('25063 54317\n') == '735545216\n'
    assert solve('86232 41348\n') == '77566161\n'
    assert solve('94882 95834\n') == '360122315\n'
    assert solve('83781 52238\n') == '188770162\n'
    assert solve('21857 94145\n') == '689996210\n'
    assert solve('7413 87155\n') == '340839315\n'
    assert solve('7683 65667\n') == '298588855\n'
    assert solve('88201 96978\n') == '508134449\n'
    assert solve('50664 46559\n') == '425318276\n'
    assert solve('60607 63595\n') == '396334239\n'
    print('OK')

if __name__ == '__main__':
    main()
