import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('mew\n') == '3\n'
    assert solve('wuffuw\n') == '5\n'
    assert solve('qqqqqqqq\n') == '0\n'
    assert solve('ijvji\n') == '4\n'
    assert solve('iiiiiii\n') == '0\n'
    assert solve('wobervhvvkihcuyjtmqhaaigvvgiaahqmtjyuchikvvhvrebow\n') == '49\n'
    assert solve('wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww\n') == '0\n'
    assert solve('wobervhvvkihcuyjtmqhaaigvahheoqleromusrartldojsjvy\n') == '50\n'
    assert solve('ijvxljt\n') == '7\n'
    assert solve('fyhcncnchyf\n') == '10\n'
    assert solve('ffffffffffff\n') == '0\n'
    assert solve('fyhcncfsepqj\n') == '12\n'
    assert solve('ybejrrlbcinttnicblrrjeby\n') == '23\n'
    assert solve('yyyyyyyyyyyyyyyyyyyyyyyyy\n') == '0\n'
    assert solve('ybejrrlbcintahovgjddrqatv\n') == '25\n'
    assert solve('oftmhcmclgyqaojljoaqyglcmchmtfo\n') == '30\n'
    assert solve('oooooooooooooooooooooooooooooooo\n') == '0\n'
    assert solve('oftmhcmclgyqaojllbotztajglsmcilv\n') == '32\n'
    assert solve('gxandbtgpbknxvnkjaajknvxnkbpgtbdnaxg\n') == '35\n'
    assert solve('gggggggggggggggggggggggggggggggggggg\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
