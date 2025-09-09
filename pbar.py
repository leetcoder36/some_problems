from typing import Iterable, Iterator
import time


def _compute_iterable_len(iterable: Iterable):
    iterator = iterable.__iter__()
    done = False
    length = 0

    while not done:
        try:
            next(iterator)
            length += 1
        except StopIteration as si:
            done = True

    return length
        

class progressVisualizer():
    def visualize(cur: int, total: int):
        pass


class percentDone(progressVisualizer):
    def __init__(self):
        print("")

    def visualize(self, cur, total):
        print ("\033[A                             \033[A")
        output_val = round((cur / total) * 100, 1)
        print(f"{output_val} %")


class progressBar(progressVisualizer):
    def __init__(self):
        print("")

    def visualize(self, cur, total):
        print ("\033[A                             \033[A")
        bars_to_print = int((cur / total) * 10)
        output = "["
        output += "|" * bars_to_print
        output += " " * (10 - bars_to_print)
        output += "]"
        print(output)
        


class pbarIterator(Iterator):
    def __init__(self, wrapped_iterator: Iterator, length: int, visualizer: progressVisualizer):
        super().__init__()
        self.wrapped_iterator = wrapped_iterator
        self.length = length
        self.iterations = 0
        self.visualizer = visualizer

    def __next__(self):
        self.visualizer.visualize(self.iterations, self.length)
        self.iterations += 1
        return next(self.wrapped_iterator)
    
    def __iter__(self):
        return self


class pbar(Iterable):
    def __init__(self, wrapped_iterable: Iterable, visualizer: progressVisualizer = percentDone()):
        super().__init__()
        self.length = _compute_iterable_len(wrapped_iterable)
        self.iterator = pbarIterator(wrapped_iterable.__iter__(), self.length, visualizer)

    def __iter__(self):
        return self.iterator
    
    def __len__(self):
        return self.length


bar = pbar([5]*2000, visualizer=progressBar())
for i in bar:
    time.sleep(0.01)

