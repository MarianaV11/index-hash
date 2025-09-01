# Hash-Based Memory Management System

## Description

This project implements a **hash-based memory management system** to store and organize data elements efficiently. Each element (e.g., names) is converted into a numeric index using a **hash function** and placed into a **bucket**.

The system supports:
- **Memory Pages**: Fixed-size pages that store a limited number of elements. When a page is full, the system moves to the next page.
- **Buckets with Overflow Handling**: Each bucket has a maximum capacity. If the main bucket is full, additional elements are stored in **overflow buckets** linked to the original bucket.
- **Hash Function**: Converts an element into a numeric value and assigns it to the appropriate bucket for fast retrieval.
- **Insertion and Retrieval**: Elements are inserted into memory page by page and bucket by bucket. Retrieval functions locate an element and return its page and bucket position.
- **Collision Management**: Tracks collisions and dynamically creates overflow buckets when necessary.

---
