import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1689\n') == '1869\n'
    assert solve('18906\n') == '18690\n'
    assert solve('2419323689\n') == '2432391689\n'
    assert solve('8589157262\n') == '5857221986\n'
    assert solve('2717172350336955863014903670481525170997949309274087058935108848979319747543008692128164875210350026\n') == '2771723503355630149036704815251709979493092740870589351088489793197475430086921281648752103500261986\n'
    assert solve('9825995656040286793128006047268547610068699214477842995873286607346639816314908021369221299622234988\n') == '2599556040286793280060472685476100686992144778429958732866073466398163149080213692212996222349881968\n'
    assert solve('100000000689\n') == '186900000000\n'
    assert solve('16891\n') == '16198\n'
    assert solve('16892\n') == '21896\n'
    assert solve('16893\n') == '31689\n'
    assert solve('16894\n') == '41986\n'
    assert solve('16895\n') == '51968\n'
    assert solve('16896\n') == '61698\n'
    assert solve('16897\n') == '71869\n'
    assert solve('16898\n') == '86198\n'
    assert solve('16899\n') == '91896\n'
    assert solve('4048169\n') == '4041968\n'
    assert solve('10994168\n') == '94116890\n'
    assert solve('168903\n') == '316890\n'
    assert solve('11689\n') == '16198\n'
    print('OK')

if __name__ == '__main__':
    main()
