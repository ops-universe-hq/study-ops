class Solution:
    def countTime(self, time: str) -> int:
        h1, h2, _, m1, m2 = time

        # Count possibilities for hours
        if h1 == '?' and h2 == '?':
            h_count = 24
        elif h1 == '?':
            if int(h2) <= 3:
                h_count = 3
            else:
                h_count = 2
        elif h2 == '?':
            if h1 == '2':
                h_count = 4
            else:
                h_count = 10
        else:
            h_count = 1

        # Count possibilities for minutes
        if m1 == '?' and m2 == '?':
            m_count = 60
        elif m1 == '?':
            m_count = 6
        elif m2 == '?':
            m_count = 10
        else:
            m_count = 1

        return h_count * m_count
