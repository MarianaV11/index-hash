from database.BucketManager import BucketManager
from database.Memory import Memory

file = "words_test.txt"


def insert_elements(memory: Memory, bucket_manager: BucketManager):
    with open(file, "r", encoding="utf-8") as f:
        lines = f.readlines()

        for line in lines:
            word = line.strip()

            if word:
                current_page, position_in_page = memory.insert_new_element(element=word)

                bucket_manager.insert_reference(index=word, page=current_page)


def main():
    lines = 0

    with open(file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    memory = Memory(elements_per_page=3, total_of_elements=len(lines))
    memory.initialize_database()

    bucket_manager = BucketManager(bucket_size=2, total_of_elements=len(lines))
    bucket_manager.initialize_buckets()

    insert_elements(memory=memory, bucket_manager=bucket_manager)

    bucket_element = bucket_manager.get_reference_by_index(index="Gabriel")

    if bucket_element:
        memory.get_element(page_number=bucket_element[1], index=bucket_element[0])
        memory.table_scan(element="Mariana")


if __name__ == "__main__":
    main()
