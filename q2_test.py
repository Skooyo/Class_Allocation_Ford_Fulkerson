import unittest
from assignment2 import Bad_AI

class TestBadAI(unittest.TestCase):

    def test1(self):
        ai = Bad_AI(["abc", "def", "ghi"])
        self.assertEqual(ai.check_word("xyz"), [])

    def test2(self):
        words = ["bake", "cake", "lake", "make"]
        ai = Bad_AI(words)
        result = ai.check_word("fake")
        self.assertCountEqual(result, ["bake", "cake", "lake", "make"])

    def test3(self):
        ai = Bad_AI(["hat", "bat", "cat"])
        result = ai.check_word("rat")
        self.assertCountEqual(result, ["hat", "bat", "cat"])

    def test4(self):
        ai = Bad_AI(["dog", "dot", "don"])
        result = ai.check_word("dop")
        self.assertCountEqual(result, ["dog", "dot", "don"])

    def test5(self):
        ai = Bad_AI(["hello", "hxllo", "hallo", "hillo"])
        result = ai.check_word("hello")
        self.assertCountEqual(result, ["hxllo", "hallo", "hillo"])

    def test6(self):
        ai = Bad_AI(["aaaa", "aaab", "aaba", "abaa", "baaa"])
        result = ai.check_word("aaaa")
        self.assertCountEqual(result, ["aaab", "aaba", "abaa", "baaa"])

    def test7(self):
        ai = Bad_AI(["word"])
        self.assertEqual(ai.check_word("word"), [])
    
    def testagain(self):
        words = ['aaa', 'abc', 'xyz', 'aba', 'aaaa']
        ai = Bad_AI(words)

        sus_list = ['aaa', 'axa', 'ab', 'xxx', 'aaab']
        expected = [
            ['aba'],
            ['aaa', 'aba'], 
            [],             
            [],             
            ['aaaa']
        ]

        for sus, exp in zip(sus_list, expected):
            with self.subTest(sus_word=sus):
                result = ai.check_word(sus)
                self.assertCountEqual(result, exp)

if __name__ == '__main__':
    unittest.main()