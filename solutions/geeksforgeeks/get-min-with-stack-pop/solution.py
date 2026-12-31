from collections import deque
def _push(a,n):
    st=deque()
    for x in a:
        st.append(min(x,st[-1]) if st else x)
    return st
def _getMinAtPop(stack):
    while stack:
        print(stack.pop(),end=' ')
