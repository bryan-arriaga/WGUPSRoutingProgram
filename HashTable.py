# Create Hash Table Class to store key-value pairs using chaining for collision resolution
class HashTable:
    def __init__(self, initial_capacity=20):
        # Initialize the table with empty buckets
        #Time complexity: O(N) where n is initial capacity
        self.buckets = []
        for i in range(initial_capacity):
            self.buckets.append([])

    # Insert or update an item in the hash table
    def insert(self, key, item):
        # Hash the key and compute index using modulo operation
        #Time Complexity: O(N) where n is number of items in bucket
        bucket_index = hash(key) % len(self.buckets)
        bucket = self.buckets[bucket_index]

        # Check if key already exists in bucket
        for pair in bucket:
            if pair[0] == key:
                # Update the existing value
                pair[1] = item
                return True

        # If key not found, add a new key-value pair to the bucket
        bucket.append([key, item])
        return True

    #   Retrieve an item from the hash table
    def lookup(self, key):
        #Time complexity: O(N) where N is number of items in bucket
        bucket_index = hash(key) % len(self.buckets)
        bucket = self.buckets[bucket_index]

        #Iterate over bucket to find the key
        for pair in bucket:
            if pair[0] == key:
                return pair[1]  # Return the value if found
        return None  # Return None if the key is not found

    # Remove an item from the hash table by key
    def remove(self, key):
        bucket_index = hash(key) % len(self.buckets)
        bucket = self.buckets[bucket_index]

        #Find and remove the key-value pair
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True
        return False  #Key was not found return False