### Scenario A — Memory leak detection
print("\n\n--- Scenario A: Memory leak detection ---\n")
import tracemalloc
import gc

request_history = []


def process_request(request_id):
    data = {
        "id": request_id,
        "status": "completed"
    }

    request_history.append(data)

# 1. Start tracemalloc
tracemalloc.start()

# 2. Process 100,000 requests
for i in range(100_000):
    process_request(i)

# 3. Print retained requests and current traced memory
current, peak = tracemalloc.get_traced_memory()
print("Retained requests:", len(request_history))
print("Current traced memory:", current, "bytes")

# 4. Run garbage collection
gc.collect()

current, peak = tracemalloc.get_traced_memory()
print("\nAfter gc.collect():")
print("Retained requests:", len(request_history))
print("Current traced memory:", current, "bytes")

# 5. Clear request history
request_history.clear()

current, peak = tracemalloc.get_traced_memory()
print("\nAfter clearing request_history:")
print("Retained requests:", len(request_history))
print("Current traced memory:", current, "bytes")

# 6. Stop tracemalloc
tracemalloc.stop()


# 7. Garbage collection cannot reclaim the dictionaries before clearing
#    because request_history still holds references to every dictionary.



### Scenario B — Bounded FIFO Cache
print("\n\n--- Scenario B: Bounded FIFO Cache ---\n")
cache = {}
MAX_CACHE_SIZE = 1000


def cache_customer(customer_id):

    # Check if the customer data is already in the cache return it if found
    if customer_id in cache:
        return cache[customer_id]

    # Check if the cache has reached its maximum size
    if len(cache) >= MAX_CACHE_SIZE:
        # Remove the oldest entry from the cache (FIFO)
        oldest_customer_id = next(iter(cache))
        del cache[oldest_customer_id]

    # Store customer data in the cache in the required format
    cache[customer_id] = {
        "id": customer_id,
        "name": f"Customer {customer_id}"
    }

    return cache[customer_id]

for i in range(100000):
    cache_customer(i)

print("Cache size:", len(cache))
print("Oldest customer ID:", next(iter(cache)))
print("Newest customer ID:", next(reversed(cache)))



### Scenario C — Memory-efficient batch processing
print("\n\n--- Scenario C: Memory-efficient batch processing ---\n")

BATCH_SIZE = 1000
TOTAL_RECORDS = 100_000

batch = []
total_processed = 0
total_batches = 0


def insert_into_database(batch):
    print(f"Inserting {len(batch)} records")


for i in range(TOTAL_RECORDS):
    customer_data = {
        "id": i,
        "name": f"Customer {i}"
    }

    batch.append(customer_data)

    if len(batch) >= BATCH_SIZE:
        insert_into_database(batch)
        total_processed += len(batch)
        total_batches += 1
        batch.clear()

# Insert any remaining records in the last batch
if len(batch) > 0:
    insert_into_database(batch)
    total_processed += len(batch)
    total_batches += 1
    batch.clear()

print("Total records processed:", total_processed)
print("Total batches processed:", total_batches)
print("Remaining records:", len(batch))
