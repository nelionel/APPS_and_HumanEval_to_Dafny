import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3060 3060\n2194 2194\n2876 2903\n2624 2624\n3007 2991\n2884 2884\n') == 'rated\n'
    assert solve('4\n1500 1500\n1300 1300\n1200 1200\n1400 1400\n') == 'unrated\n'
    assert solve('5\n3123 3123\n2777 2777\n2246 2246\n2246 2246\n1699 1699\n') == 'maybe\n'
    assert solve('2\n1 1\n1 1\n') == 'maybe\n'
    assert solve('2\n4126 4126\n4126 4126\n') == 'maybe\n'
    assert solve('10\n446 446\n1331 1331\n3594 3594\n1346 1902\n91 91\n3590 3590\n2437 2437\n4007 3871\n2797 699\n1423 1423\n') == 'rated\n'
    assert solve('10\n4078 4078\n2876 2876\n1061 1061\n3721 3721\n143 143\n2992 2992\n3279 3279\n3389 3389\n1702 1702\n1110 1110\n') == 'unrated\n'
    assert solve('10\n4078 4078\n3721 3721\n3389 3389\n3279 3279\n2992 2992\n2876 2876\n1702 1702\n1110 1110\n1061 1061\n143 143\n') == 'maybe\n'
    assert solve('2\n3936 3936\n2967 2967\n') == 'maybe\n'
    assert solve('2\n1 1\n2 2\n') == 'unrated\n'
    assert solve('2\n2 2\n1 1\n') == 'maybe\n'
    assert solve('2\n2 1\n1 2\n') == 'rated\n'
    assert solve('2\n2967 2967\n3936 3936\n') == 'unrated\n'
    assert solve('3\n1200 1200\n1200 1200\n1300 1300\n') == 'unrated\n'
    assert solve('3\n3 3\n2 2\n1 1\n') == 'maybe\n'
    assert solve('3\n1 1\n1 1\n2 2\n') == 'unrated\n'
    assert solve('2\n3 2\n3 2\n') == 'rated\n'
    assert solve('3\n5 5\n4 4\n3 4\n') == 'rated\n'
    assert solve('3\n200 200\n200 200\n300 300\n') == 'unrated\n'
    assert solve('3\n1 1\n2 2\n3 3\n') == 'unrated\n'
    print('OK')

if __name__ == '__main__':
    main()
