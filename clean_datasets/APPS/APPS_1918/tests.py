import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 4 5\nABABA\n') == '11\n'
    assert solve('5\n1 2 3 4 5\nAAAAA\n') == '15\n'
    assert solve('1\n1\nB\n') == '1\n'
    assert solve('10\n1 9 7 6 2 4 7 8 1 3\nABBABAABBB\n') == '33\n'
    assert solve('100\n591 417 888 251 792 847 685 3 182 461 102 348 555 956 771 901 712 878 580 631 342 333 285 899 525 725 537 718 929 653 84 788 104 355 624 803 253 853 201 995 536 184 65 205 540 652 549 777 248 405 677 950 431 580 600 846 328 429 134 983 526 103 500 963 400 23 276 704 570 757 410 658 507 620 984 244 486 454 802 411 985 303 635 283 96 597 855 775 139 839 839 61 219 986 776 72 729 69 20 917\nBBBAAABBBABAAABBBBAAABABBBBAAABAAABBABABAAABABABBABBABABAAAABAABABBBBBBBABBAAAABAABABABAABABABAABBAB\n') == '30928\n'
    assert solve('3\n1 1 1\nBAA\n') == '3\n'
    assert solve('3\n2 1 2\nBAB\n') == '4\n'
    assert solve('2\n1 1\nBB\n') == '2\n'
    assert solve('1\n1\nA\n') == '1\n'
    assert solve('2\n1 1\nAB\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
