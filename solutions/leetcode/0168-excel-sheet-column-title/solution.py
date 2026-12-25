class Solution:
 def convertToTitle(self,columnNumber:int)->str:
  s=''
  while columnNumber:
   columnNumber-=1;columnNumber,r=divmod(columnNumber,26);s=chr(65+r)+s
  return s
