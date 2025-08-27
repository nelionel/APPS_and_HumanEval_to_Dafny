import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'searchRange'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([5, 7, 7, 8, 8, 10], [8]) == [3, 4]
    assert fn([5, 7, 7, 8, 8, 10], [6]) == [-1, -1]
    assert fn([], [0]) == [-1, -1]
    print('OK')

if __name__ == '__main__':
    main()
