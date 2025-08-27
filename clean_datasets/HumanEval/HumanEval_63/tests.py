

METADATA = {}


def check(candidate):
    assert candidate(2) == 1
    assert candidate(1) == 0
    assert candidate(5) == 4
    assert candidate(8) == 24
    assert candidate(10) == 81
    assert candidate(12) == 274
    assert candidate(14) == 927


from solution import fibfib as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
