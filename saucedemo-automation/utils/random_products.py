import random


def get_random_indexes(
        total_products,
        count=4):

    if count > total_products:

        raise ValueError(
            "Count cannot exceed "
            "available products"
        )

    return random.sample(
        range(total_products),
        count
    )