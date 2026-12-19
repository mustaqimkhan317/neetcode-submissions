class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for items in nums:
            counts[items] = counts.get(items, 0) + 1

        sorted_items = sorted(counts.items(), key=lambda item: item[1], reverse=True)
        sorted_counts = dict(sorted_items)

        all_keys = list(sorted_counts)
        top_two_keys = all_keys[:k]

        return top_two_keys