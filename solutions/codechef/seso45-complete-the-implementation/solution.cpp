void countingSort(vector<int>& a){
 if(a.empty())return;
 int lo=a[0],hi=lo;
 for(int x:a){if(x<lo)lo=x;if(x>hi)hi=x;}
 vector<int> c(1LL+hi-lo);
 for(int x:a)++c[x-lo];
 int j=0;
 for(int i=0;i<(int)c.size();++i)
 while(c[i]-->0)a[j++]=lo+i;
}
