import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n1 2 3 4\n') == '1'
    assert solve('4 3\n1 2 3 4\n') == '2'
    assert solve('5 3\n5 3 4 2 6\n') == '2'
    assert solve('6 4\n5 3 50 2 4 5\n') == '3'
    assert solve('9 6\n61893 41300 6953 17157 3356 96839 77399 31252 37704\n') == '31252'
    assert solve('4 4\n99402 47701 84460 34277\n') == '47701'
    assert solve('3 2\n60105 66958 8251\n') == '8251'
    assert solve('8 2\n53334 11332 30400 32538 96555 59257 53063 32571\n') == '11332'
    assert solve('7 7\n20569 28739 17283 56309 61086 8910 52918\n') == '56309'
    assert solve('2 2\n5 10\n') == '5'
    assert solve('10 4\n91239 51189 50977 96098 56330 55725 6448 7351 60071 93359\n') == '50977'
    assert solve('3 3\n25875 65787 4273\n') == '25875'
    assert solve('6 3\n36914 69317 77398 81226 65499 13860\n') == '36914'
    assert solve('7 7\n75226 32953 72514 65185 20228 97478 86174\n') == '86174'
    assert solve('7 4\n42794 67289 74431 27073 23448 20525 18468\n') == '23448'
    assert solve('4 4\n42834 68994 51974 47316\n') == '51974'
    assert solve('3 2\n57537 28477 3814\n') == '3814'
    assert solve('2 2\n1123 82409\n') == '1123'
    assert solve('4 2\n93648 34841 31096 95128\n') == '31096'
    assert solve('7 7\n87348 10537 16568 51995 43500 80087 61886\n') == '80087'
    print('OK')

if __name__ == '__main__':
    main()
