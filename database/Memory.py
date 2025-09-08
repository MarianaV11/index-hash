import math
from typing import List

from loguru import logger

from database.Page import Page


class Memory:
    def __init__(self, total_of_elements, elements_per_page):
        self.total_of_elements: int = total_of_elements
        self.total_of_pages: int = math.ceil(total_of_elements / elements_per_page)
        self.elements_per_page: int = elements_per_page

        self.current_page: int = 0
        self.position_in_page: int = 0

        self.memory: List[Page] = []

    def initialize_database(self):
        logger.success(
            f"Initializing memory with {self.total_of_pages} pages in memory."
        )

        for i in range(self.total_of_pages):
            self.memory.append(Page(size=self.elements_per_page, page_number=i))

        logger.success(
            f"Database initialized with all Page instances. -- Pages={self.total_of_pages}"
        )

    def insert_new_element(self, element) -> tuple:
        try:
            if self.current_page >= self.total_of_pages:
                raise IndexError("All pages are full!")

            page = self.memory[self.current_page]

            if self.position_in_page >= self.elements_per_page:
                self.current_page += 1

                if self.current_page >= self.total_of_pages:
                    raise IndexError("All pages are full!")

                self.position_in_page = 0
                page = self.memory[self.current_page]

            page.insert_element(element=element)
            # logger.info(
            #     f"ELEMENT INSERTED: Page={self.current_page}, Position in Page={self.position_in_page}, Element={element}"
            # )

            self.position_in_page += 1
            return self.current_page, self.position_in_page - 1

        except Exception as error:
            logger.error(f"ERROR: Trying to insert an element into a page: {error}")

    def get_element(self, page_number, index):
        page: Page = self.memory[page_number]
        return page.get_element_in_page(index=index)

    def table_scan(self, element):
        pages_read = 0
        for page in self.memory:
            pages_read += 1
            found = page.get_element_in_page(index=element)

            if found:
                logger.success(
                    f"[table_scan] Element found: {found}, Page: {page.page_number}"
                )
                return {"found": True, "page": page.page_number, "cost": pages_read}

        logger.error(f"[table_scan] Element not found: {element}")
        return {"found": False, "page": None, "cost": pages_read}

    def __repr__(self):
        return repr(self.memory)
