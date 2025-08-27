

METADATA = {}


def check(candidate):
    assert candidate(1) == 1
    assert candidate(6) == 21
    assert candidate(11) == 66
    assert candidate(30) == 465
    assert candidate(100) == 5050


from solution import sum_to_n as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
