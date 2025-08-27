

METADATA = {}


def check(candidate):
    assert candidate(10) == 55
    assert candidate(1) == 1
    assert candidate(8) == 21
    assert candidate(11) == 89
    assert candidate(12) == 144


from solution import fib as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
