#!/usr/bin/env python3
"""Bounds for the number of distinct people recorded in two lists.

Each list must already count distinct individuals. Overlap counts people
whose identities match across both lists. The result describes
only people recorded in at least one list. No files or network are used.
Python 3.9+, standard library. Run with --help for the command syntax.
"""
import argparse


def bounds(a, b, minimum_overlap=0, maximum_overlap=None):
    """Return the smallest and largest possible sizes of the union, inclusive."""
    if type(a) is not int or type(b) is not int or min(a, b) < 0:
        raise ValueError('List sizes must be non-negative integers.')
    if maximum_overlap is None:
        maximum_overlap = min(a, b)
    if type(minimum_overlap) is not int or type(maximum_overlap) is not int:
        raise ValueError('Overlap limits must be integers.')
    if not 0 <= minimum_overlap <= maximum_overlap <= min(a, b):
        raise ValueError('Require 0 <= minimum overlap <= maximum overlap <= smaller list size.')
    return a + b - maximum_overlap, a + b - minimum_overlap


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('a', type=int, help='people in the first list')
    parser.add_argument('b', type=int, help='people in the second list')
    parser.add_argument('--min-overlap', type=int, default=0, help='fewest possible shared people')
    parser.add_argument('--max-overlap', type=int, help='most possible shared people')
    args = parser.parse_args()
    try:
        low, high = bounds(args.a, args.b, args.min_overlap, args.max_overlap)
    except ValueError as error:
        parser.error(str(error))
    print('Distinct people recorded across the two lists')
    print('Lower bound:', low)
    print('Upper bound:', high)
    print('People absent from both lists are outside the count.')


if __name__ == '__main__':
    main()
