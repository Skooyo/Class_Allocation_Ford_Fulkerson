import unittest
from assignment2 import crowdedCampus, Bad_AI
from copy import deepcopy

class TestA2(unittest.TestCase):
    def validate_allocation(
        self, n, m, time_preferences, proposed_classes, minimum_satisfaction, allocation
    ):
        # Check correct type and length
        self.assertIsInstance(allocation, list)
        self.assertEqual(len(allocation), n)

        # Class counts and satisfaction count
        counts = [0] * m
        satisfied = 0

        for i in range(n):
            class_id = allocation[i]
            self.assertTrue(0 <= class_id < m)
            counts[class_id] += 1
            time_slot = proposed_classes[class_id][0]
            if time_slot in time_preferences[i][:5]:
                satisfied += 1

        # Check class capacity constraints
        for j in range(m):
            min_cap, max_cap = proposed_classes[j][1], proposed_classes[j][2]
            self.assertGreaterEqual(counts[j], min_cap)
            self.assertLessEqual(counts[j], max_cap)

        # Check minimum satisfaction
        self.assertGreaterEqual(satisfied, minimum_satisfaction)
        
    # def test_f_q1_1(self):
    #     n = 10000
    #     m = 100
    #     time_preferences = [list(range(0,20)) for _ in range(9999)] + [[5] + [0, 1, 2, 3, 4] + list(range(6,20))]
    #     proposed_classes = []
    #     for _ in range(5):
    #         for i in range(20):
    #             proposed_classes.append([i, 50, 100])
    #     minimum_satisfaction = 2501
    #     print("Starting test")
    #     allocation = crowdedCampus(n, m, deepcopy(time_preferences), deepcopy(proposed_classes), minimum_satisfaction)
    #     self.validate_allocation(n, m, deepcopy(time_preferences), deepcopy(proposed_classes), minimum_satisfaction, allocation)
    #     print("Test 1 passed")
    #     allocation = crowdedCampus(n, m, deepcopy(time_preferences), deepcopy(proposed_classes), minimumSatisfaction = 2502)
    #     self.assertIsNone(allocation)
    #     print("Test 2 passed")
    #     allocation = crowdedCampus(n, m-1, deepcopy(time_preferences), deepcopy(proposed_classes[:-1]), minimum_satisfaction)
    #     self.assertIsNone(allocation)
    #     print("Test 3 passed")
    #     temp = deepcopy(proposed_classes)
    #     temp[-1][2] -= 1
    #     allocation = crowdedCampus(n, m, deepcopy(time_preferences), temp, minimum_satisfaction)
    #     self.assertIsNone(allocation)
    #     print("Test 4 passed")

    def test_f_q2_1(self):
        sus_word = "abcdefghijklmnopqrstuvwxyz"
        inpList = []
        for i in range(len(sus_word)):
            for j in range(len(sus_word)):
                if i == j: continue
                inpList.append(sus_word[:i] + sus_word[j] + sus_word[i+1:])
        ai = Bad_AI(inpList)
        self.assertCountEqual(inpList, ai.check_word(sus_word))
        for i in range(len(sus_word)):
            test = ai.check_word(sus_word[:-i])
            self.assertEqual([], test)
            if i != 0:
                test = ai.check_word(sus_word[i:])
                self.assertEqual([], test)
                test = ai.check_word(sus_word[:i] + sus_word[i+1:])
                self.assertEqual([], test)

if __name__ == "__main__":
    unittest.main()