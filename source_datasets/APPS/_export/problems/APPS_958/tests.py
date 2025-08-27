import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 26\nbear\n') == 'zcar\n'
    assert solve('2 7\naf\n') == 'hf\n'
    assert solve('3 1000\nhey\n') == '-1\n'
    assert solve('5 50\nkzsij\n') == 'zaiij\n'
    assert solve('5 500\nvsdxg\n') == '-1\n'
    assert solve('1 0\na\n') == 'a\n'
    assert solve('1 1\ng\n') == 'f\n'
    assert solve('1 25\nr\n') == '-1\n'
    assert solve('1 15\no\n') == '-1\n'
    assert solve('10 100\naddaiyssyp\n') == 'zzzzcyssyp\n'
    assert solve('50 100\ntewducenaqgpilgftjcmzttrgebnyldwfgbtttrygaiqtkgbjb\n') == 'azazecenaqgpilgftjcmzttrgebnyldwfgbtttrygaiqtkgbjb\n'
    assert solve('2 1\nzz\n') == 'yz\n'
    assert solve('8 8\nabcdefgh\n') == 'ibcdefgh\n'
    assert solve('1 25\nz\n') == 'a\n'
    assert solve('1 24\nz\n') == 'b\n'
    assert solve('1 24\ny\n') == 'a\n'
    assert solve('2 49\nzz\n') == 'ab\n'
    assert solve('1 26\na\n') == '-1\n'
    assert solve('1 25\na\n') == 'z\n'
    assert solve('4 17\nrzsq\n') == 'azsq\n'
    print('OK')

if __name__ == '__main__':
    main()
