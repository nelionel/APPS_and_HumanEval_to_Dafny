import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 3\nHello\n') == '2\nHe\nllo\n'
    assert solve('10 9 5\nCodeforces\n') == '2\nCodef\norces\n'
    assert solve('6 4 5\nPrivet\n') == '-1\n'
    assert solve('8 1 1\nabacabac\n') == '8\na\nb\na\nc\na\nb\na\nc\n'
    assert solve('1 1 1\n1\n') == '1\n1\n'
    assert solve('10 8 1\nuTl9w4lcdo\n') == '10\nu\nT\nl\n9\nw\n4\nl\nc\nd\no\n'
    assert solve('20 6 4\nfmFRpk2NrzSvnQC9gB61\n') == '5\nfmFR\npk2N\nrzSv\nnQC9\ngB61\n'
    assert solve('30 23 6\nWXDjl9kitaDTY673R5xyTlbL9gqeQ6\n') == '5\nWXDjl9\nkitaDT\nY673R5\nxyTlbL\n9gqeQ6\n'
    assert solve('40 14 3\nSOHBIkWEv7ScrkHgMtFFxP9G7JQLYXFoH1sJDAde\n') == '6\nSOHBIkWEv7Scrk\nHgMtFFxP9G7JQL\nYXF\noH1\nsJD\nAde\n'
    assert solve('50 16 3\nXCgVJUu4aMQ7HMxZjNxe3XARNiahK303g9y7NV8oN6tWdyXrlu\n') == '8\nXCgVJUu4aMQ7HMxZ\njNxe3XARNiahK303\ng9y\n7NV\n8oN\n6tW\ndyX\nrlu\n'
    assert solve('60 52 8\nhae0PYwXcW2ziQCOSci5VaElHLZCZI81ULSHgpyG3fuZaP0fHjN4hCKogONj\n') == '2\nhae0PYwXcW2ziQCOSci5VaElHLZCZI81ULSHgpyG3fuZaP0fHjN4\nhCKogONj\n'
    assert solve('70 50 5\n1BH1ECq7hjzooQOZdbiYHTAgATcP5mxI7kLI9rqA9AriWc9kE5KoLa1zmuTDFsd2ClAPPY\n') == '14\n1BH1E\nCq7hj\nzooQO\nZdbiY\nHTAgA\nTcP5m\nxI7kL\nI9rqA\n9AriW\nc9kE5\nKoLa1\nzmuTD\nFsd2C\nlAPPY\n'
    assert solve('80 51 8\no2mpu1FCofuiLQb472qczCNHfVzz5TfJtVMrzgN3ff7FwlAY0fQ0ROhWmIX2bggodORNA76bHMjA5yyc\n') == '10\no2mpu1FC\nofuiLQb4\n72qczCNH\nfVzz5TfJ\ntVMrzgN3\nff7FwlAY\n0fQ0ROhW\nmIX2bggo\ndORNA76b\nHMjA5yyc\n'
    assert solve('90 12 7\nclcImtsw176FFOA6OHGFxtEfEyhFh5bH4iktV0Y8onIcn0soTwiiHUFRWC6Ow36tT5bsQjgrVSTcB8fAVoe7dJIWkE\n') == '10\nclcImtsw176F\nFOA6OHGFxtEf\nEyhFh5bH4ikt\nV0Y8onIcn0so\nTwiiHUF\nRWC6Ow3\n6tT5bsQ\njgrVSTc\nB8fAVoe\n7dJIWkE\n'
    assert solve('100 25 5\n2SRB9mRpXMRND5zQjeRxc4GhUBlEQSmLgnUtB9xTKoC5QM9uptc8dKwB88XRJy02r7edEtN2C6D60EjzK1EHPJcWNj6fbF8kECeB\n') == '20\n2SRB9\nmRpXM\nRND5z\nQjeRx\nc4GhU\nBlEQS\nmLgnU\ntB9xT\nKoC5Q\nM9upt\nc8dKw\nB88XR\nJy02r\n7edEt\nN2C6D\n60Ejz\nK1EHP\nJcWNj\n6fbF8\nkECeB\n'
    assert solve('100 97 74\nxL8yd8lENYnXZs28xleyci4SxqsjZqkYzkEbQXfLQ4l4gKf9QQ9xjBjeZ0f9xQySf5psDUDkJEtPLsa62n4CLc6lF6E2yEqvt4EJ\n') == '-1\n'
    assert solve('51 25 11\nwpk5wqrB6d3qE1slUrzJwMFafnnOu8aESlvTEb7Pp42FDG2iGQn\n') == '-1\n'
    assert solve('70 13 37\nfzL91QIJvNoZRP4A9aNRT2GTksd8jEb1713pnWFaCGKHQ1oYvlTHXIl95lqyZRKJ1UPYvT\n') == '-1\n'
    assert solve('10 3 1\nXQ2vXLPShy\n') == '10\nX\nQ\n2\nv\nX\nL\nP\nS\nh\ny\n'
    assert solve('4 2 3\naaaa\n') == '2\naa\naa\n'
    print('OK')

if __name__ == '__main__':
    main()
