import unittest
from assignment2 import crowdedCampus, Bad_AI

class TestCrowdedCampus(unittest.TestCase):
    def validate_allocation(self, n, m, time_preferences, proposed_classes, minimum_satisfaction, allocation):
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

    def test1(self):
        n, m = 1, 1
        time_preferences = [[0] + list(range(1, 20))]
        proposed_classes = [[0, 1, 1]]
        min_satisfaction = 1
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)

    def test2(self):
        n, m = 4, 2
        time_preferences = [[0] + list(range(1, 20))] * 4
        proposed_classes = [[0, 2, 2], [0, 2, 2]]
        min_satisfaction = 4
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)

    def test3(self):
        n, m = 3, 2
        time_preferences = [list(range(20)) for _ in range(n)]
        proposed_classes = [[0, 2, 3], [1, 2, 3]]
        min_satisfaction = 0
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.assertIsNone(allocation)

    def test4(self):
        n, m = 5, 2
        time_preferences = [
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [1] + list(range(2, 20)) + [0],
            [1] + list(range(2, 20)) + [0]
        ]
        proposed_classes = [[0, 0, 3], [1, 0, 3]]
        min_satisfaction = 3
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)

    def test5(self):
        import random
        random.seed(42)
        n, m = 10, 3
        time_preferences = [random.sample(range(20), 20) for _ in range(n)]
        proposed_classes = [
            [0, 2, 4],
            [5, 2, 4],
            [10, 2, 4]
        ]
        min_satisfaction = 5
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        if allocation:
            self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)

    def test5b(self):
        n, m = 10, 3
        time_preferences = [[3, 0, 8, 7, 16, 2, 11, 1, 10, 17, 12, 6, 18, 15, 13, 9, 4, 14, 5, 19], [17, 13, 7, 14, 8, 12, 18, 0, 2, 6, 5, 4, 11, 1, 19, 16, 15, 10, 3, 9], [11, 8, 1, 14, 3, 16, 6, 17, 18, 4, 9, 5, 15, 19, 0, 13, 12, 7, 10, 2], [3, 12, 8, 14, 11, 2, 5, 13, 19, 10, 4, 1, 16, 9, 18, 17, 6, 15, 7, 0], [17, 7, 10, 1, 18, 13, 0, 12, 5, 6, 4, 16, 3, 9, 11, 2, 8, 19, 15, 14], [14, 4, 8, 18, 7, 11, 17, 13, 16, 9, 6, 10, 5, 1, 12, 19, 3, 0, 2, 15], [4, 5, 13, 2, 12, 6, 9, 7, 8, 19, 11, 0, 1, 18, 10, 16, 14, 17, 15, 3], [5, 14, 0, 8, 19, 16, 1, 10, 4, 12, 18, 3, 2, 7, 13, 11, 17, 6, 15, 9], [0, 3, 11, 9, 7, 19, 18, 16, 1, 17, 15, 10, 2, 8, 5, 13, 6, 4, 12, 14], [17, 6, 9, 12, 11, 7, 8, 14, 1, 3, 10, 15, 5, 0, 4, 16, 13, 2, 18, 19]]
        proposed_classes = [
            [0, 2, 4],
            [5, 2, 4],
            [10, 2, 4]
        ]
        min_satisfaction = 5
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        if allocation:
            self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)
            
    def test6(self):
        n = 5
        m = 1
        time_preferences = [list(range(20)) for _ in range(n)]
        proposed_classes = [[0, 5, 5]]
        min_satisfaction = 5
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)

    def test7(self):
        n = 6
        m = 3
        time_preferences = [[j] + list(range(20)) for j in [0, 0, 1, 1, 2, 2]]
        proposed_classes = [[0, 2, 2], [1, 2, 2], [2, 2, 2]]
        min_satisfaction = 6
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)

    def test8(self):
        n = 4
        m = 2
        time_preferences = [[19,18,17,16,15] + list(range(15)) for _ in range(n)]
        proposed_classes = [[0, 2, 3], [1, 1, 2]]
        min_satisfaction = 4
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.assertIsNone(allocation)

    def test9(self):
        n = 6
        m = 2
        time_preferences = [[5] + list(range(20)) for _ in range(n)]
        proposed_classes = [[5, 3, 3], [5, 3, 3]]
        min_satisfaction = 6
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)

    def test10(self):
        n = 4
        m = 2
        time_preferences = [[0] + list(range(1, 20)),
                            [1] + list(range(2, 20)) + [0],
                            [1] + list(range(2, 20)) + [0],
                            [2] + list(range(3, 20)) + [0, 1]] # ADDED: Aaron
        proposed_classes = [[0, 1, 2], [1, 1, 2]]
        min_satisfaction = 2
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, min_satisfaction)
        self.validate_allocation(n, m, time_preferences, proposed_classes, min_satisfaction, allocation)



class TestAdditionalCases(unittest.TestCase):
    def test1(self):
        assert crowdedCampus(
            1, 1,
            [list(range(20))],
            [[0, 1, 1]],
            1
        ) == [0]

    def test2(self):
        assert crowdedCampus(
            2, 1,
            [list(range(20)), list(range(20))],
            [[0, 2, 2]],
            2
        ) == [0, 0]

    def test3(self):
        assert crowdedCampus(
            2, 2,
            [[1, 0] + list(range(2, 20)), list(range(20))],
            [[1, 1, 1], [0, 1, 1]],
            2
        ) == [0, 1]

    def test4(self):
        assert crowdedCampus(
            3, 2,
            [[0, 1] + list(range(2, 20)),
            [1, 0] + list(range(2, 20)),
            [0, 1] + list(range(2, 20))],
            [[0, 2, 2], [1, 1, 2]],
            3
        ) == [0, 1, 0]

    def test5(self):
        assert crowdedCampus(
            4, 2,
            [[0, 1] + list(range(2, 20)) for _ in range(2)]
            + [[1, 0] + list(range(2, 20)) for _ in range(2)],
            [[0, 2, 2], [1, 2, 2]],
            4
        ) == [0, 0, 1, 1]

    def test6(self):
        assert crowdedCampus(
            3, 2,
            [list(range(20)) for _ in range(3)],
            [[0, 1, 2], [0, 1, 2]],
            3
        ) == [0, 0, 1] or [0, 1, 0] # ADDED: Aaron

    def test7(self):
        assert crowdedCampus(
            4, 2,
            [list(range(20)) for _ in range(4)],
            [[0, 2, 2], [0, 2, 2]],
            4
        ) == [0, 0, 1, 1]

class TestCrowdedCampus2(unittest.TestCase):
    def check(self, n, m, time_preferences, proposed_classes, minimum_satisfaction, allocation):
        self.assertIsInstance(allocation, list)
        self.assertEqual(len(allocation), n)
        for a in allocation:
            self.assertTrue(0 <= a < m)
        counts = [0] * m
        for a in allocation:
            counts[a] += 1
        for j, (_, min_cap, max_cap) in enumerate(proposed_classes):
            self.assertTrue(min_cap <= counts[j] <= max_cap)
        satisfied = 0
        for i, a in enumerate(allocation):
            time_slot = proposed_classes[a][0]
            if time_slot in time_preferences[i][:5]:
                satisfied += 1
        self.assertGreaterEqual(satisfied, minimum_satisfaction)

    def test1(self):
        n = 10
        m = 2
        time_preferences = [[5] + [t for t in range(20) if t != 5] for _ in range(n)]
        proposed_classes = [[5, 0, 6], [5, 0, 6]]
        minimum_satisfaction = 10
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, minimum_satisfaction)
        self.check(n, m, time_preferences, proposed_classes, minimum_satisfaction, allocation)

    def test2(self):
        import random
        random.seed(1337)
        n = 50
        m = 5
        time_preferences = [random.sample(list(range(20)), 20) for _ in range(n)]
        proposed_classes = []
        for j in range(m):
            slot = j * 4
            min_cap = 5
            max_cap = 15
            proposed_classes.append([slot, min_cap, max_cap])
        minimum_satisfaction = 20
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, minimum_satisfaction)
        if allocation is not None:
            self.check(n, m, time_preferences, proposed_classes, minimum_satisfaction, allocation)

    def test3(self):
        n = 5
        m = 2
        time_preferences = [
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20))
        ]
        proposed_classes = [[19, 2, 3], [19, 2, 3]]
        minimum_satisfaction = 1
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, minimum_satisfaction)
        self.assertIsNone(allocation)
        
    def test4(self):
        n = 10
        m = 2
        time_preferences = [list(range(20)) for _ in range(n)]
        proposed_classes = [[0, 0, 4], [1, 0, 4]]
        minimum_satisfaction = 0
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, minimum_satisfaction)
        self.assertIsNone(allocation)

    def test5(self):
        n = 10
        m = 2
        time_preferences = [list(range(20)) for _ in range(n)]
        proposed_classes = [[0, 5, 5], [1, 5, 5]]
        minimum_satisfaction = 0
        allocation = crowdedCampus(n, m, time_preferences, proposed_classes, minimum_satisfaction)
        self.check(n, m, time_preferences, proposed_classes, minimum_satisfaction, allocation)

class TestCampusTwo(unittest.TestCase):
    def validate_allocation(self, n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation):
        self.assertIsInstance(allocation, list)
        self.assertEqual(len(allocation), n)
        counts = [0] * m
        satisfied = 0
        for i in range(n):
            class_id = allocation[i]
            self.assertTrue(0 <= class_id < m)
            counts[class_id] += 1
            time_slot = proposedClasses[class_id][0]
            if time_slot in timePreferences[i][:5]:
                satisfied += 1
        for j in range(m):
            min_cap, max_cap = proposedClasses[j][1], proposedClasses[j][2]
            self.assertGreaterEqual(counts[j], min_cap)
            self.assertLessEqual(counts[j], max_cap)
        self.assertGreaterEqual(satisfied, minimumSatisfaction)


    def test1(self):
        n, m = 1, 1
        timePreferences = [list(range(20))]
        proposedClasses = [[0, 1, 1]]
        minimumSatisfaction = 1
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test2(self):
        n, m = 2, 1
        timePreferences = [list(range(20)), list(range(20))]
        proposedClasses = [[0, 2, 2]]
        minimumSatisfaction = 2
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test3(self):
        n, m = 2, 2
        timePreferences = [[1, 0] + list(range(2, 20)), list(range(20))]
        proposedClasses = [[1, 1, 1], [0, 1, 1]]
        minimumSatisfaction = 2
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test4(self):
        n, m = 3, 2
        timePreferences = [[0, 1] + list(range(2, 20)), [1, 0] + list(range(2, 20)), [0, 1] + list(range(2, 20))]
        proposedClasses = [[0, 2, 2], [1, 1, 2]]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test5(self):
        n, m = 4, 2
        timePreferences = [[0, 1] + list(range(2, 20)) for _ in range(2)] + [[1, 0] + list(range(2, 20)) for _ in range(2)]
        proposedClasses = [[0, 2, 2], [1, 2, 2]]
        minimumSatisfaction = 4
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test6(self):
        n, m = 3, 2
        timePreferences = [list(range(20)) for _ in range(3)]
        proposedClasses = [[0, 1, 2], [0, 1, 2]]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test7(self):
        n, m = 4, 2
        timePreferences = [list(range(20)) for _ in range(4)]
        proposedClasses = [[0, 2, 2], [0, 2, 2]]
        minimumSatisfaction = 4
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test8(self):
        n, m = 3, 2
        timePreferences = [
            [0,1,2,3,4] + [t for t in range(20) if t not in [0,1,2,3,4]],
            [0,1,2,3,4] + [t for t in range(20) if t not in [0,1,2,3,4]],
            [1,0,2,3,4] + [t for t in range(20) if t not in [1,0,2,3,4]]
        ]
        proposedClasses = [[0, 2, 2], [1, 1, 2]]
        minimumSatisfaction = 2
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)
    


    def test9(self):
        n, m = 1, 1
        timePreferences = [[0] + list(range(1, 20))]
        proposedClasses = [[0, 1, 1]]
        minimumSatisfaction = 1
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test10(self):
        n, m = 4, 2
        timePreferences = [[0] + list(range(1, 20))] * 4
        proposedClasses = [[0, 2, 2], [0, 2, 2]]
        minimumSatisfaction = 4
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test11(self):
        n, m = 3, 2
        timePreferences = [list(range(20)) for _ in range(n)]
        proposedClasses = [[0, 2, 3], [1, 2, 3]]
        minimumSatisfaction = 0
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)

    def test12(self):
        n, m = 5, 2
        timePreferences = [
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [1] + list(range(2, 20)) + [0],
            [1] + list(range(2, 20)) + [0]
        ]
        proposedClasses = [[0, 1, 3], [1, 1, 3]]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)


    def test13(self):
        n = 5
        m = 1
        timePreferences = [list(range(20)) for _ in range(n)]
        proposedClasses = [[0, 5, 5]]
        minimumSatisfaction = 5
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test14(self):
        n = 6
        m = 3
        timePreferences = [[j] + list(range(20)) for j in [0, 0, 1, 1, 2, 2]]
        proposedClasses = [[0, 2, 2], [1, 2, 2], [2, 2, 2]]
        minimumSatisfaction = 6
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test15(self):
        n = 4
        m = 2
        timePreferences = [[19,18,17,16,15] + list(range(15)) for _ in range(n)]
        proposedClasses = [[0, 2, 3], [1, 1, 2]]
        minimumSatisfaction = 4
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)

    def test16(self):
        n = 6
        m = 2
        timePreferences = [[5] + list(range(20)) for _ in range(n)]
        proposedClasses = [[5, 3, 3], [5, 3, 3]]
        minimumSatisfaction = 6
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test17(self):
        n = 4
        m = 2
        timePreferences = [[0] + list(range(1, 20)),
                            [1] + list(range(2, 20)) + [0],
                            [1] + list(range(2, 20)) + [0],
                            [2] + list(range(3, 20)) + [0]+[1]]
        proposedClasses = [[0, 1, 2], [1, 1, 2]]
        minimumSatisfaction = 2
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test18(self):
        n = 10
        m = 2
        timePreferences = [[5] + [t for t in range(20) if t != 5] for _ in range(n)]
        proposedClasses = [[5, 1, 6], [5, 1, 6]]
        minimumSatisfaction = 10
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test19(self):
        n = 5
        m = 2
        timePreferences = [
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20)),
            [0] + list(range(1, 20))
        ]
        proposedClasses = [[19, 2, 3], [19, 2, 3]]
        minimumSatisfaction = 1
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)
        
    def test20(self):
        n = 10
        m = 2
        timePreferences = [list(range(20)) for _ in range(n)]
        proposedClasses = [[0, 1, 4], [1, 1, 4]]
        minimumSatisfaction = 0
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)

    def test21(self):
        n = 10
        m = 2
        timePreferences = [list(range(20)) for _ in range(n)]
        proposedClasses = [[0, 5, 5], [1, 5, 5]]
        minimumSatisfaction = 0
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test22(self):
            n = 4
            m = 2
            timePreferences = [[0] + list(range(1, 20)),
                                [0] + list(range(1, 20)),
                                [0] + list(range(1, 20)),
                                [0] + list(range(1, 20))]
            proposedClasses = [[0, 1, 20], [5, 3, 20]]
            minimumSatisfaction = 1
        
            allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
            self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)
            
    def test23(self):
            n = 7
            m = 3
            timePreferences = [[0] + list(range(1, 20)),
                                [0] + list(range(1, 20)),
                                [0] + list(range(1, 20)),
                                [0] + list(range(1, 20)),
                                [0] + list(range(1, 20)),
                                [0] + list(range(1, 20)),
                                [0] + list(range(1, 20))]

            proposedClasses = [[0, 1, 20], [0, 3, 5] ,[5, 3, 20]]
            minimumSatisfaction = 2
            allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
            self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)


    def test24(self):
        n = 8
        m = 2
        minimumSatisfaction = 6          
        timePreferences = [
            [0, 1] + list(range(2, 20))  for _ in range(n)]

        proposedClasses = [[0, 4, 8],   [1, 4, 8],   ]
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n, m, timePreferences, proposedClasses, minimumSatisfaction, allocation)

    def test25(self):
        n = 2
        m = 2
        timePreferences = [
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [1, 2, 3, 4, 0] + list(range(5, 20)),
        ]
        proposedClasses = [
            [0, 2, 3],
            [1, 1, 2],
        ]
        minimumSatisfaction = 2
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.assertIsNone(allocation)

    def test26(self):
        n = 3
        m = 2
        timePreferences = [
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [1, 2, 3, 4, 0] + list(range(5, 20)),
            [0, 1, 2, 3, 4] + list(range(5, 20)),
        ]
        proposedClasses = [
            [0, 2, 3],
            [1, 1, 2],
        ]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction, allocation)

    def test27(self):
        n = 4
        m = 2
        timePreferences = [
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [1, 0, 2, 3, 4] + list(range(5, 20)),
            [1, 0, 2, 3, 4] + list(range(5, 20)),
        ]
        proposedClasses = [
            [0, 2, 2],
            [1, 2, 2],
        ]
        minimumSatisfaction = 4
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction, allocation)

    def test28(self):
        n = 50
        m = 5
        timePreferences = [list(range(20)) for _ in range(n)]
        proposedClasses = [[i, 10, 15] for i in range(5)]
        minimumSatisfaction = 40
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction, allocation)

    def test29(self):
        n = 4
        m = 2
        timePreferences = [
            [10, 11, 12, 13, 14] + [i for i in range(20) if i not in [10,11,12,13,14]],
            [10, 11, 12, 13, 14] + [i for i in range(20) if i not in [10,11,12,13,14]],
            [10, 11, 12, 13, 14] + [i for i in range(20) if i not in [10,11,12,13,14]],
            [10, 11, 12, 13, 14] + [i for i in range(20) if i not in [10,11,12,13,14]],
        ]
        proposedClasses = [
            [0, 2, 4],
            [1, 2, 4],
        ]
        minimumSatisfaction = 1
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.assertIsNone(allocation)

    def test30(self):
        n = 3
        m = 2
        timePreferences = [
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [1, 2, 3, 4, 0] + list(range(5, 20)),
            [0, 1, 2, 3, 4] + list(range(5, 20)),
        ]
        proposedClasses = [
            [0, 2, 3],
            [1, 2, 3],
        ]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.assertIsNone(allocation)

    def test31(self):
        n = 4
        m = 2
        timePreferences = [
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
        ]
        proposedClasses = [
            [0, 2, 3],
            [1, 2, 3],
        ]
        minimumSatisfaction = 1
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.assertIsNone(allocation)

    def test32(self):
        n = 4
        m = 2
        timePreferences = [
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [0, 1, 2, 3, 4] + list(range(5, 20)),
            [0, 1, 2, 3, 4] + list(range(5, 20)),
        ]
        proposedClasses = [
            [0, 2, 4],
            [1, 1, 3],
        ]
        minimumSatisfaction = 4
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction, allocation)

    def test33(self):
        n = 4
        m = 2
        timePreferences = [
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
            [5, 6, 7, 8, 9] + [i for i in range(20) if i not in [5,6,7,8,9]],
        ]
        proposedClasses = [
            [0, 2, 4],
            [1, 2, 4],
        ]
        minimumSatisfaction= 1
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.assertIsNone(allocation)
    
    def test34(self):
        n = 3
        m = 2
        timePreferences = [
            [0, 1, 2, 3, 4] + list(range(5, 20)),     
            [0, 1, 2, 3, 4]+ list(range(5, 20)),     
            [5, 6, 7, 8, 9] + [0,1,2,3,4] + list(range(10,20))   
        ]
        proposedClasses = [
            [0, 1, 2], 
            [1, 1, 2], 
        ]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.assertIsNone(allocation)    

    def test35(self):
        n, m = 3, 2
        proposedClasses = [
            [0, 2, 3],  
            [1, 1, 3],  
        ]
        timePreferences = [
            [0, 1, 2, 3, 4] + list(range(5, 20)),  
            [1, 2, 3, 4, 5] + list(range(6, 20)) + [0],  
            [5, 6, 7, 8, 9] + list(range(0, 5)) + list(range(10, 20)),  
        ]
        minimumSatisfaction = 1
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction,allocation)

    def test36(self):
        n = 5  
        m = 2  
        timePreferences = [
            [0, 1, 2, 3, 4],
            [0, 1, 2, 3, 4],
            [0, 1, 2, 3, 4],
            [0, 1, 2, 3, 4],
            [0, 1, 2, 3, 4],
        ]
        proposedClasses = [
            [0, 1, 5],
            [1, 2, 5],
        ]
        minimumSatisfaction = 5  
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction,allocation)

    def test37(self):
        n = 4  
        m = 2  

        
        
        
        timePreferences = [
            [0]+ list(range(2, 20)),  
            [0]+ list(range(2, 20)),  
            [1]+ list(range(2, 20)),  
            [1]+ list(range(2, 20)),  
        ]
        
        
        proposedClasses = [
            (0, 1, 3),  
            (1, 1, 3),  
        ]

        
        minimumSatisfaction = 4
        allocation = crowdedCampus(n,m,timePreferences,proposedClasses,minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction,allocation)
    
    def test38(self):
        n = 6
        m = 3 
        timePreferences = [
            [0, 1] + list(range(2, 20)),   
            [0, 1] + list(range(2, 20)),   
            [1, 0] + list(range(2, 20)),   
            [1, 0] + list(range(2, 20)),   
            [0, 1] + list(range(2, 20)),   
            [2, 0] + list(range(2, 20)) + [1],  
        ]
        proposedClasses = [
            (0, 2, 6),   
            (1, 2, 4),   
            (2, 1, 5),   
        ]
        minimumSatisfaction = 6  
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction,allocation)
    
    def test39(self):
        n = 3
        m = 2
        timePreferences = [
            [0] + list(range(2, 20)),  
            [0] + list(range(2, 20)), 
            [0] + list(range(2, 20)),  
        ]
        proposedClasses = [
            (0, 0, 3),  
            (1, 2, 3),  
        ]
        minimumSatisfaction = 3  
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)
    
    def test40(self):
        n = 2
        m = 2
        timePreferences = [
            [0] + list(range(2, 20)),
            [1] + list(range(2, 20)),  
        ]
        proposedClasses = [
            (0, 2, 2),  
            (1, 2, 2),  
        ]
        minimumSatisfaction = 2  
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)
    
    def test41(self):
        n = 3
        m = 2
        timePreferences = [
            [0] + list(range(2, 20)),  
            [0] + list(range(2, 20)),  
            [0] + list(range(2, 20)),  
        ]
        proposedClasses = [
            (0, 0, 3),  
            (1, 2, 2), 
        ]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)
    
    def test42(self):
        n = 4
        m = 2
        timePreferences = [
            [0] + list(range(1, 20)),  
            [0] + list(range(1, 20)),  
            [0] + list(range(1, 20)),  
            [0] + list(range(1, 20)),  
        ]
        proposedClasses = [
            (0, 2, 4),
            (1, 2, 2),  
        ]
        minimumSatisfaction = 2  
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction,allocation)
    
    def test43(self):
        n = 3
        m = 2
        timePreferences = [
            [0, 1] + list(range(2, 20)), 
            [1, 0] + list(range(2, 20)),  
            [1, 0] + list(range(2, 20)),  
        ]
        proposedClasses = [
            (0, 1, 2),  
            (1, 2, 2), 
        ]
        minimumSatisfaction = 3
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.validate_allocation(n,m,timePreferences,proposedClasses,minimumSatisfaction,allocation)
    
    def test44(self):
        n = 6
        m = 2
        timePreferences = [list(range(0, 20))] * 6
        proposedClasses = [[0, 5, 10], [5, 1, 10]]
        minimumSatisfaction = 6
        allocation = crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction)
        self.assertIsNone(allocation)


if __name__ == "__main__":
    unittest.main(verbosity=2)