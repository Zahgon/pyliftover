'''
Interval Tree data structure for indexing a set of 
integer intervals of the form [start, end).

http://en.wikipedia.org/wiki/Interval_tree

Copyright 2013, Konstantin Tretyakov.
http://kt.era.ee/

Licensed under MIT license.
'''


class IntervalTree:
    '''
    Interval Tree data structure for indexing a set of 
    integer intervals of the form [start, end). 
    
    See: http://en.wikipedia.org/wiki/Interval_tree

    The tree assumes it is covered in intervals reasonably uniformly (reasonable assumption for our liftOver purposes),
    and always picks its center as the middle point between the prespecified "min" and "max" values. 
    No removal operation is implemented.
    
    >>> t = IntervalTree(0, 100)
    >>> t.query(2)
    []
    >>> t.add_interval(10, 25)
    >>> t.add_interval(15, 27)
    >>> t.sort()
    >>> t.query(10)
    [(10, 25, None)]
    >>> t.query(24)
    [(10, 25, None), (15, 27, None)]
    >>> t.query(25)
    [(15, 27, None)]
    >>> t.query(27)
    []
    '''
    __slots__ = ['min', 'max', 'center', 'single_interval', 'left_subtree', 'right_subtree', 
                 'mid_sorted_by_start', 'mid_sorted_by_end']

    def __init__(self, min, max):
        '''
        Creates a tree node for keeping intervals somewhere in the range [min...max).
        '''
        self.min = int(min)
        self.max = int(max)
        assert self.min < self.max
        self.center = (min + max)/2
        self.single_interval = None # We take special care of trees which only contain a single interval
        self.left_subtree = None  # Intervals which are all strictly to the left of center.
        self.right_subtree = None # Intervals which are all strictly to the right of center.
        self.mid_sorted_by_start = []  # Intervals which contain center, sorted by start position
        self.mid_sorted_by_end = []    # Same intervals, sorted by end position.
    
    def add_interval(self, start, end, data=None):
        '''
        Inserts an interval to the tree. 
        Note that when inserting we do not maintain appropriate sorting of the "mid" data structure.
        This should be done after all intervals are inserted.
        '''
        pass
            
    def _add_interval(self, start, end, data=None):
        pass
    
    def sort(self):
        '''
        Must be invoked after all intevals have been added to sort mid_** arrays.
        '''
        pass
    
    def query(self, x):
        '''
        Returns all intervals in the tree, which overlap given point, i.e. all (start, end, data) records, for which (start <= x < end).
        '''
        pass
    
    def _query(self, x, result):
        '''
        Same as self.query, but uses a provided list to accumulate results into.
        '''
        pass

    def __len__(self):
        '''
        The number of intervals maintained in the tree.
        Note that adding zero- or negative-size intervals does not affect its size (they are not registered).
        
        >>> t = IntervalTree(0, 100)
        >>> t.add_interval(1, 10)
        >>> t.add_interval(20, 30)
        >>> t.add_interval(20, 20)
        >>> t.add_interval(20, 19)
        >>> len(t)
        2
        '''
        
        if self.single_interval is None:
            return 0
        elif self.single_interval != 0:
            return 1
        else:
            size = len(self.mid_sorted_by_start)
            if self.left_subtree is not None:
                size += len(self.left_subtree)
            if self.right_subtree is not None:
                size += len(self.right_subtree)
            return size
            
    def __iter__(self):
        if self.single_interval is None:
            return
        elif self.single_interval != 0:
            yield self.single_interval
        else:
            if self.left_subtree is not None:
                for s in self.left_subtree:
                    yield s
            for s in self.mid_sorted_by_start:
                yield s
            if self.right_subtree is not None:
                for s in self.right_subtree:
                    yield s

