import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\nabcabca\n') == '5\n'
    assert solve('8\nabcdefgh\n') == '8\n'
    assert solve('100\nmhnzadklojbuumkrxjayikjhwuxihgkinllackcavhjpxlydxcmhnzadklojbuumkrxjayikjhwuxihgkinllackcavhjpxlydxc\n') == '51\n'
    assert solve('99\ntrolnjmzxxrfxuexcqpjvefndwuxwsukxwmjhhkqmlzuhrplrtrolnjmzxxrfxuexcqpjvefndwuxwsukxwmjhhkqmlzuhrplrm\n') == '51\n'
    assert solve('100\nyeywsnxcwslfyiqbbeoaawtmioksfdndptxxcwzfmrpcixjbzvicijofjrbcvzaedglifuoczgjlqylddnsvsjfmfsccxbdveqgu\n') == '100\n'
    assert solve('8\naaaaaaaa\n') == '5\n'
    assert solve('4\nabab\n') == '3\n'
    assert solve('7\nababbcc\n') == '6\n'
    assert solve('7\nabcaabc\n') == '7\n'
    assert solve('10\naaaaaaaaaa\n') == '6\n'
    assert solve('6\naabbbb\n') == '6\n'
    assert solve('6\nabbbba\n') == '6\n'
    assert solve('9\nabcdeabcd\n') == '9\n'
    assert solve('10\nabcdabcefg\n') == '10\n'
    assert solve('9\naaaaaaaaa\n') == '6\n'
    assert solve('10\nababababab\n') == '7\n'
    assert solve('9\nzabcdabcd\n') == '9\n'
    assert solve('5\naaaaa\n') == '4\n'
    assert solve('10\nadcbeadcfg\n') == '10\n'
    assert solve('12\nabcabcabcabc\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
