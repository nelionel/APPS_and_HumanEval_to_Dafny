import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abcd\n') == '4\n'
    assert solve('bbb\n') == '1\n'
    assert solve('yzyz\n') == '2\n'
    assert solve('abcdefghijklmnopqrstuvwxyabcdefghijklmnopqrstuvwxy\n') == '25\n'
    assert solve('zclkjadoprqronzclkjadoprqronzclkjadoprqron\n') == '14\n'
    assert solve('zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz\n') == '1\n'
    assert solve('xyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxy\n') == '2\n'
    assert solve('y\n') == '1\n'
    assert solve('ervbfotfedpozygoumbmxeaqegouaqqzqerlykhmvxvvlcaos\n') == '49\n'
    assert solve('zyzzzyyzyyyzyyzyzyzyzyzzzyyyzzyzyyzzzzzyyyzzzzyzyy\n') == '50\n'
    assert solve('zzfyftdezzfyftdezzfyftdezzfyftdezzfyftdezzfyftde\n') == '8\n'
    assert solve('yehcqdlllqpuxdsaicyjjxiylahgxbygmsopjbxhtimzkashs\n') == '49\n'
    assert solve('yyyyzzzyzzzyzyzyzyyyyyzzyzyzyyyyyzyzyyyzyzzyyzzzz\n') == '49\n'
    assert solve('zkqcrhzlzsnwzkqcrhzlzsnwzkqcrhzlzsnwzkqcrhzlzsnw\n') == '12\n'
    assert solve('xxyxxyxxyxxyxxyxxyxxyxxyxxyxxyxxyxxyxxyxxyxxyxxy\n') == '3\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaaaaaab\n') == '25\n'
    assert solve('aabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaaba\n') == '4\n'
    assert solve('pqqpqqpqqpqqpqqpqqpqqpqqpqqpqqpqqppqppqppqppqppq\n') == '48\n'
    assert solve('zxkljaqzxkljaqzxkljaqzxkljaqzxrljaqzxkljaqzxkljaq\n') == '49\n'
    assert solve('abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwx\n') == '50\n'
    print('OK')

if __name__ == '__main__':
    main()
