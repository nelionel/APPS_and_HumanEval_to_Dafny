import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n0 0\n1 1\n') == '1\n'
    assert solve('1\n1 1\n') == '-1\n'
    assert solve('1\n-188 17\n') == '-1\n'
    assert solve('1\n71 -740\n') == '-1\n'
    assert solve('4\n-56 -858\n-56 -174\n778 -858\n778 -174\n') == '570456\n'
    assert solve('2\n14 153\n566 -13\n') == '91632\n'
    assert solve('2\n-559 894\n314 127\n') == '669591\n'
    assert solve('1\n-227 -825\n') == '-1\n'
    assert solve('2\n-187 583\n25 13\n') == '120840\n'
    assert solve('2\n-337 451\n32 -395\n') == '312174\n'
    assert solve('4\n-64 -509\n-64 960\n634 -509\n634 960\n') == '1025362\n'
    assert solve('2\n-922 -505\n712 -683\n') == '290852\n'
    assert solve('2\n-1000 -1000\n-1000 0\n') == '-1\n'
    assert solve('2\n-1000 -1000\n0 -1000\n') == '-1\n'
    assert solve('4\n-414 -891\n-414 896\n346 -891\n346 896\n') == '1358120\n'
    assert solve('2\n56 31\n704 -121\n') == '98496\n'
    assert solve('4\n-152 198\n-152 366\n458 198\n458 366\n') == '102480\n'
    assert solve('3\n-890 778\n-418 296\n-890 296\n') == '227504\n'
    assert solve('4\n852 -184\n852 724\n970 -184\n970 724\n') == '107144\n'
    assert solve('1\n858 -279\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
