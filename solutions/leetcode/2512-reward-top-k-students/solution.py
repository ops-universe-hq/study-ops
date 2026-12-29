class Solution:
    def topStudents(self, positive_feedback, negative_feedback, report, student_id, k):
        points = dict.fromkeys(positive_feedback,3)
        points.update(dict.fromkeys(negative_feedback,-1))
        ranks = [(-sum(points.get(w,0) for w in text.split()),i) for text,i in zip(report,student_id)]
        return [i for _,i in sorted(ranks)[:k]]
