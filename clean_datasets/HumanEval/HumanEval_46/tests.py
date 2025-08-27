

METADATA = {}


def check(candidate):
    assert candidate(5) == 4
    assert candidate(8) == 28
    assert candidate(10) == 104
    assert candidate(12) == 386


from solution import fib4 as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
