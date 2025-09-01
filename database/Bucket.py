from loguru import logger


class Bucket:
    def __init__(self, size, bucket_instance):
        self.bucket_instance: int = bucket_instance
        self.size: int = size

        self.data: int = []

        self.overflow = 1

    def save_element(self, index, page):
        if len(self.data) >= self.size:
            raise ValueError(f"The current bucket is full!: {self.size}")
        self.data.append({"index": index, "page": page})

    def get_element(self, index) -> tuple | None:
        for data in self.data:
            if data["index"] == index:
                return data

        logger.warning(
            f"The index={index} wasn't find in the current bucket instance={self.bucket_instance}."
        )

        return None

    def __repr__(self):
        return repr(self.data)
