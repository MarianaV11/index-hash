import math
from typing import List

from loguru import logger

from database.Bucket import Bucket
from utils.word_to_number import word_to_number


class BucketManager:
    def __init__(self, total_of_elements, bucket_size):
        self.total_of_buckets = math.ceil(total_of_elements / bucket_size)
        self.bucket_size = bucket_size

        self.collisions = 0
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
            logger.warning(
                f"Colission Detected: Collisions={self.collisions}, Bucket: {bucket.bucket_instance}, Bucket Overflow: {bucket.overflow}"
            )

            overflow_buckets = self.buckets[bucket_index][1:]

            space_found = False
            if overflow_buckets:
                for idx, overflow in enumerate(overflow_buckets):
                    if len(overflow.data) < self.bucket_size:
                        space_found = True
                        overflow.save_element(index=index, page=page)
                        logger.warning(
                            f"Colission Detected: Element Saved in bucket overflow: {idx}"
                        )

            if not space_found:
                new_bucket = Bucket(bucket_instance=bucket_index, size=self.bucket_size)
                self.buckets[bucket_index].append(new_bucket)

                new_bucket.save_element(index=index, page=page)

                logger.warning(
                    f"Colission Detected: Element Saved in a new bucket: {bucket.overflow + 1}"
                )
                bucket.overflow += 1

        logger.info(f"BUCKET REFERENCE: Bucket Index={bucket_index}")

    def get_reference_by_index(self, index) -> tuple | None:
        bucket_index = self.hash(index=index)

        buckets = self.buckets[bucket_index]

        for idx, bucket in enumerate(buckets):
            data = bucket.get_element(index=index)

            if data:
                logger.success(
                    f"[Bucket] Information about element founded: {data} - Bucket: {bucket_index}, Bucket Position: {idx}"
                )

                return data

        logger.error(
            f"We can't find the information about the element. bucket_index={bucket_index}"
        )

        return None

    def hash(self, index) -> int:
        number = word_to_number(word=index) ** 97
        bucket = number % self.total_of_buckets

        return bucket

    def __repr__(self):
        return repr(self.buckets)
