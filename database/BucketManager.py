import math
import hashlib
from typing import List

from loguru import logger

from database.Bucket import Bucket
#from utils.word_to_number import word_to_number


class BucketManager:
    def __init__(self, total_of_elements, bucket_size):
        #para o calculo no app.py
        self.total_of_elements = total_of_elements 
        self.total_of_buckets = math.ceil(total_of_elements / bucket_size)
        self.bucket_size = bucket_size

        self.collisions = 0
        self.overflows = 0
        self.buckets: List[List[Bucket]] = []

    def initialize_buckets(self):
        logger.success(
            f"Initializing buckets instance with {self.total_of_buckets} buckets."
        )

        for i in range(self.total_of_buckets):
            self.buckets.append([Bucket(bucket_instance=i, size=self.bucket_size)])

        logger.success("Buckets initialized with all main buckets instances.")

    def insert_reference(self, index, page):
        bucket_index = self.hash(index=index)

        bucket = self.buckets[bucket_index][0]

        if len(bucket.data) < self.bucket_size:
            bucket.save_element(index=index, page=page)
        else:
            self.collisions += 1

            # logger.warning(
            #     f"Colission Detected: Collisions={self.collisions}, Bucket: {bucket.bucket_instance}, Total Overflows: {self.overflows}"
            # )
            overflow_buckets = self.buckets[bucket_index][1:]
            space_found = False
            if overflow_buckets:
                for idx, overflow in enumerate(overflow_buckets):
                    if len(overflow.data) < self.bucket_size:
                        space_found = True
                        overflow.save_element(index=index, page=page)
                        # logger.warning(
                        #     f"Colission Detected: Element Saved in bucket overflow: {idx}"
                        # )
                        break
                
            if not space_found:
                self.overflows += 1
                new_bucket = Bucket(bucket_instance=bucket_index, size=self.bucket_size)
                self.buckets[bucket_index].append(new_bucket)

                new_bucket.save_element(index=index, page=page)

                # logger.warning(
                #     f"Colission Detected: Element Saved in a new bucket: {self.overflows},{bucket_index}"
                # )

    def get_reference_by_index(self, index) -> dict | None:
        bucket_index = self.hash(index=index)
        buckets_to_search = self.buckets[bucket_index]
        cost = 0

        for bucket in buckets_to_search:
            cost += 1
            data = bucket.get_element(index=index)
            if data:
                logger.success(
                    f"[Bucket] Information about element founded: {data} - Bucket: {bucket_index}, Cost: {cost}"
                )
                # Retorna um dicionário com os dados e o custo
                return {"page": data[1], "cost": cost}

        logger.error(
            f"We can't find the information about the element. bucket_index={bucket_index}, Cost: {cost}"
        )
        # Se não encontrar, retorna o custo da busca mal-sucedida
        return {"page": None, "cost": cost}

        return None

    def hash(self, index) -> int:
        return int(hashlib.md5(index.encode()).hexdigest(), 16) % self.total_of_buckets

    def __repr__(self):
        return repr(self.buckets)
