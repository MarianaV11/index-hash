from database.BucketManager import BucketManager
from database.Memory import Memory


def insert_elements(memory: Memory, bucket_manager: BucketManager):
    with open("words.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

        for line in lines:
            word = line.strip()

            if word:
                current_page, position_in_page = memory.insert_new_element(element=word)

                bucket_manager.insert_reference(index=word, page=current_page)


def main():
    lines = 0

    with open("words.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    memory = Memory(elements_per_page=50000, total_of_elements=len(lines))
    memory.initialize_database()

    bucket_manager = BucketManager(bucket_size=1000, total_of_elements=len(lines))
    bucket_manager.initialize_buckets()

    insert_elements(memory=memory, bucket_manager=bucket_manager)

    print(bucket_manager.get_reference_by_index(index="Felipe"))


if __name__ == "__main__":
    main()
