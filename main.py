import heapq
import random


class PriorityQueue:
    def __init__(self):
        self._heap = []

    def insert(self, item, priority):
        heapq.heappush(self._heap, (priority, item))

    def delete(self, item):
        index = self._find_index(item)
        if index != -1:
            self._heap[index] = self._heap[-1]
            self._heap.pop()
            heapq._siftup(self._heap, index)
            heapq._siftdown(self._heap, 0, index)

    def extract_max(self):
        if self._heap:
            return heapq.heappop(self._heap)[1]
        else:
            return None

    def change_priority(self, item, new_priority):
        index = self._find_index(item)
        if index != -1:
            old_priority, _ = self._heap[index]
            self._heap[index] = (new_priority, item)
            if new_priority < old_priority:
                heapq._siftup(self._heap, index)
            else:
                heapq._siftdown(self._heap, 0, index)

    def print_queue(self):
        print([(priority, item) for priority, item in self._heap])

    def _find_index(self, item):
        for i, (priority, element) in enumerate(self._heap):
            if element == item:
                return i
        return -1


if __name__ == "__main__":
    pq = PriorityQueue()

    for _ in range(20):
        pq.insert(random.randint(0, 10000), random.randint(11, 31))

    print("Initial Queue:")
    pq.print_queue()

    while True:
        print("\nChoose an operation:")
        print("1. Insert")
        print("2. Delete")
        print("3. Extract Max")
        print("4. Change Priority")
        print("5. Print Queue")
        print("6. Exit")

        choice = input("> ")

        if choice == '1':
            pq.insert(int(input("Enter item to insert: ")), int(input("Enter priority: ")))
        elif choice == '2':
            pq.delete(int(input("Enter item to delete: ")))
        elif choice == '3':
            print("Extracted max item:", pq.extract_max())
        elif choice == '4':
            pq.change_priority(int(input("Enter item to change priority: ")), int(input("Enter new priority: ")))
        elif choice == '5':
            pq.print_queue()
        elif choice == '6':
            break
        else:
            print("Invalid choice.")
