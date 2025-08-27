import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\naAbB\n') == '0\n'
    assert solve('4\naBaCaB\n') == '3\n'
    assert solve('5\nxYyXzZaZ\n') == '2\n'
    assert solve('26\naAbBcCdDeEfFgGhHiIjJkKlLmMnNoOpPqQrRsStTuUvVwWxXyY\n') == '0\n'
    assert solve('26\nzAyBxCwDvEuFtGsHrIqJpKoLnMmNlOkPjQiRhSgTfUeVdWcXbY\n') == '13\n'
    assert solve('5\naArRaRaR\n') == '2\n'
    assert solve('2\ndA\n') == '1\n'
    assert solve('2\ncB\n') == '1\n'
    assert solve('10\nhNcMeXsSlHsUwYeMcA\n') == '7\n'
    assert solve('100\nqDpInBmCrFwXpDbFgOzVvOcEmJrUcToAdEwEgTvBvBfWwRpGyEaXgDdRwVlQnYgWmWhMrHaIzPyXvGaFlRsVzHhZrOuVpXrKxFzAmWwPlFtNfPtJxVmLuHjKfYyArHrEnSwSzOvDpQhCgCqLlAcNpGhXrEeFuCmAqIkXyYtSsQwIxJzNiIuTgEbVuWrMwPrAlLyKaZ\n') == '42\n'
    assert solve('2\ndD\n') == '0\n'
    assert solve('2\ndE\n') == '1\n'
    assert solve('3\ndDdD\n') == '0\n'
    assert solve('3\ndEdD\n') == '1\n'
    assert solve('3\ndEeD\n') == '1\n'
    assert solve('3\ndEeF\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
