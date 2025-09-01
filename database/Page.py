class Page:
    def __init__(self, size, page_number):
        self.size = size
        self.data = []

        self.page_number = page_number

    def insert_element(self, element):
        if len(self.data) >= self.size:
            raise ValueError(f"The current page is full!: {self.size}")
        self.data.append(element)

    def get_element_in_page(self, index) -> str | None:
        for data in self.data:
            if data == index:
                return data

        return None

    def __repr__(self):
        return repr(self.data)
