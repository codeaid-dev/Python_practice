class Counter:
    count = 0
    def __init__(self):
        print('in',end=' ')
        Counter.count += 1
    def __del__(self):
        print('del',end=' ')
        Counter.count -= 1
    @classmethod
    def how_many(cls):
        return cls.count
    @staticmethod
    def get_count():
        return Counter.count

a = Counter()
b = Counter()
# Counter()
Counter()
a = None
c = Counter()
del b
print(f'how_many: {Counter.how_many()}')
print(f'get_count: {Counter.get_count()}')