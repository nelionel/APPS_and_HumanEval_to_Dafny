import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 4 3 1\n') == '0\n'
    assert solve('9 3 8 10\n') == '2\n'
    assert solve('9 4 3 10\n') == '2\n'
    assert solve('9 8 2 10\n') == '2\n'
    assert solve('1 1 1 1\n') == '0\n'
    assert solve('10 7 2 7\n') == '2\n'
    assert solve('8 2 6 10\n') == '2\n'
    assert solve('8 1 2 10\n') == '3\n'
    assert solve('6 1 4 10\n') == '3\n'
    assert solve('1000000 951981 612086 60277\n') == '174\n'
    assert solve('1000000 587964 232616 62357\n') == '177\n'
    assert solve('1000000 948438 69861 89178\n') == '211\n'
    assert solve('1000000000 504951981 646612086 602763371\n') == '17360\n'
    assert solve('1000000000 81587964 595232616 623563697\n') == '17657\n'
    assert solve('1000000000 55 60 715189365\n') == '37707\n'
    assert solve('1000000000 85 61 857945620\n') == '41279\n'
    assert solve('1000000000 55 85 423654797\n') == '28970\n'
    assert solve('1000000000 63 65 384381709\n') == '27600\n'
    assert solve('1000000000 44 30 891773002\n') == '42159\n'
    assert solve('1000000000 6 97 272656295\n') == '23250\n'
    print('OK')

if __name__ == '__main__':
    main()
