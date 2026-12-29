import email.utils as e,re
for _ in range(int(input())):
    name,addr=e.parseaddr(input())
    if re.fullmatch(r'[A-Za-z][\w.-]*@[A-Za-z]+\.[A-Za-z]{1,3}',addr,re.ASCII):
        print(e.formataddr((name,addr)))
