import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 3 4\n') == '4\n'
    assert solve('1 2 2 5\n') == '3\n'
    assert solve('500000 500000 500000 500000\n') == '1\n'
    assert solve('276 391 634 932\n') == '5866404\n'
    assert solve('32 89 451 476\n') == '72384\n'
    assert solve('312 691 867 992\n') == '8474760\n'
    assert solve('13754 30499 132047 401293\n') == '4295124366365\n'
    assert solve('52918 172310 225167 298306\n') == '397906079342811\n'
    assert solve('89222 306288 442497 458131\n') == '438635064141040\n'
    assert solve('86565 229134 356183 486713\n') == '1559833368660730\n'
    assert solve('80020 194147 335677 436452\n') == '974333728068282\n'
    assert solve('90528 225462 336895 417903\n') == '1043176084391535\n'
    assert solve('3949 230053 337437 388426\n') == '826068482390575\n'
    assert solve('63151 245667 252249 435270\n') == '169962000619247\n'
    assert solve('463 530 612 812\n') == '1134444\n'
    assert solve('88 234 815 988\n') == '2011556\n'
    assert solve('109 231 723 880\n') == '1797811\n'
    assert solve('122 463 520 815\n') == '4668275\n'
    assert solve('405 482 518 655\n') == '398268\n'
    assert solve('415 444 528 752\n') == '573750\n'
    print('OK')

if __name__ == '__main__':
    main()
