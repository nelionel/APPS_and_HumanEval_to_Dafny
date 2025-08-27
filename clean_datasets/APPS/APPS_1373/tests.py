import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '10\n'
    assert solve('200000 200001\n') == '1\n'
    assert solve('141421 35623\n') == '220280457\n'
    assert solve('1 1\n') == '3\n'
    assert solve('1 2\n') == '1\n'
    assert solve('200000 2\n') == '324066529\n'
    assert solve('200000 1\n') == '324266530\n'
    assert solve('154242 56347\n') == '520400358\n'
    assert solve('123333 101429\n') == '175623902\n'
    assert solve('105711 80705\n') == '801552417\n'
    assert solve('1447 717\n') == '256934074\n'
    assert solve('1497 268\n') == '513038946\n'
    assert solve('1775 1333\n') == '145585306\n'
    assert solve('102060 4\n') == '510041231\n'
    assert solve('192121 6\n') == '122171677\n'
    assert solve('112685 2\n') == '664159314\n'
    assert solve('159613 159606\n') == '5745909\n'
    assert solve('126016 126012\n') == '1890206\n'
    assert solve('156694 156691\n') == '1566925\n'
    print('OK')

if __name__ == '__main__':
    main()
