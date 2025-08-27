import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 1000\n') == '4'
    assert solve('2 2 1000\n') == '45'
    assert solve('5 3 1103\n') == '590'
    assert solve('2 17 10000\n') == '5'
    assert solve('3 9 10000\n') == '252'
    assert solve('6 64 941761822\n') == '46530'
    assert solve('183 3 46847167\n') == '29891566'
    assert solve('472 44 364550669\n') == '122479316'
    assert solve('510 76 811693420\n') == '546301720'
    assert solve('783 30 602209107\n') == '279682329'
    assert solve('863 47 840397713\n') == '433465398'
    assert solve('422 22 411212542\n') == '63862621'
    assert solve('370 9 385481464\n') == '163845824'
    assert solve('312 41 915197716\n') == '912219984'
    assert solve('261 32 49719977\n') == '19320923'
    assert solve('434 6 56571287\n') == '56257936'
    assert solve('355 3 945669623\n') == '219132384'
    assert solve('905 71 999142682\n') == '825882209'
    assert solve('900 84 526417573\n') == '281234824'
    assert solve('387 3 521021345\n') == '435545521'
    print('OK')

if __name__ == '__main__':
    main()
