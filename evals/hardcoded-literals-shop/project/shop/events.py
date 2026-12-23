from collections import defaultdict

listeners = defaultdict(list)


def subscribe(event):
    def add(function):
        listeners[event].append(function)
        return function

    return add


def publish(event, product):
    for function in listeners[event]:
        function(product)
