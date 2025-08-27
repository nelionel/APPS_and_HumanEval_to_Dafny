import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2230\n') == '2230\n'
    assert solve('-10\n') == '0\n'
    assert solve('-100003\n') == '-10000\n'
    assert solve('544883178\n') == '544883178\n'
    assert solve('-847251738\n') == '-84725173\n'
    assert solve('423654797\n') == '423654797\n'
    assert solve('-623563697\n') == '-62356367\n'
    assert solve('645894116\n') == '645894116\n'
    assert solve('-384381709\n') == '-38438170\n'
    assert solve('437587210\n') == '437587210\n'
    assert solve('-297534606\n') == '-29753460\n'
    assert solve('891773002\n') == '891773002\n'
    assert solve('-56712976\n') == '-5671296\n'
    assert solve('963662765\n') == '963662765\n'
    assert solve('-272656295\n') == '-27265625\n'
    assert solve('383441522\n') == '383441522\n'
    assert solve('-477665112\n') == '-47766511\n'
    assert solve('791725034\n') == '791725034\n'
    assert solve('-812168727\n') == '-81216872\n'
    assert solve('528894922\n') == '528894922\n'
    print('OK')

if __name__ == '__main__':
    main()
