import sys


def bill_refund(costs, excluded, charged):
    fair_share = (sum(costs) - costs[excluded]) // 2
    return charged - fair_share


if __name__ == '__main__':
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    count, excluded = next(tokens), next(tokens)
    costs = [next(tokens) for _ in range(count)]
    charged = next(tokens)
    refund = bill_refund(costs, excluded, charged)
    print(refund if refund else 'Bon Appetit')
