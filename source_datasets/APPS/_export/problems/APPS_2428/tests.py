import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nababcd\nabcba\na\nb\ndefi\nfed\nxyz\nx\n') == 'YES\nNO\nNO\nYES\n'
    assert solve('3\nababc\nabcba\nfeded\ndefed\nababcfeded\nabcdebafed\n') == 'YES\nYES\nYES\n'
    assert solve('1\nbbbaaaaabbabaabbbbaabbbbabbaabbaababbbbbbababbababbbaaaaaaabaababbbaababbbbababbbabbbbbabaabbaaaabaa\nbbbababbaabbbbbaabaaabaababaaaabaabbbabbababaaabba\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
