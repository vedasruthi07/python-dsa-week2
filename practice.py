m=int(input())
for _ in range(m):
    v,s=map(int,input().split())
    a=list(map(int,input().split()))
    p=list(map(int,input().split()))
    i=0
    j=0
    ans=[]
    while i<v and j<s:
        if a[i]<=p[j]:
            ans.append(a[i])
            i+=1
        else:
            ans.append(p[j])
            j+=1

    while i<v:
        ans.append(a[i])
        i+=1 
    while j<s:
        ans.append(p[j])
        j+=1 
print(*ans)

m=int(input())
for _ in range(m):
    v,s=map(int,input().split())
    a=list(map(int,input().split()))
    left=a[:s+1]
    right=a[s+1:]
    i=0
    j=0 
    res=[]
    while i<len(left)and j<len(right):
        if left[i]<=right[j]:
            res.append(left[i])
            i+=1 
        else:
            res.append(right[j])
            j+=1 
    while i<len(left):
        res.append(left[i])
        i+=1
    while j<len(right):
        res.append(right[j])
        j+=1
for _ in range(m):
    print(*res)
s=input()
seen=set()
c=0
l=0 
for i in range(len(s)) :
    while s[i]in seen:
        seen.remove(s[l])
        l+=1
    seen.add(s[i])
    c=max(c,i-l+1)
print(c)
li=list(map(int,input().split()))
t=int(input())
l=0 
r=len(li)-1
while l<r:
    cur=li[l]+li[r]
    if cur==t:
        print("found")
        break
    elif cur<t:
        l+=1 
    else:
        r-=1'''
v=list(map(int,input().split()))
t=int(input())
l=0 
r=len(v)-1 
found=False
while l<r:
    cur=v[l]+v[r] 
    if cur==t:
        print("TRUE")
        found=True
        break 
        
    elif cur<t:
        l+=1 
    else:
        r-=1 
if not found:
    print("False")
    



        
    '''s=input()
seen=set()
l=0
c=0
for i in range(len(s)):
    while s[i] in seen:
        seen.remove(s[i])
        l+=1
    seen.add(s[i])
    c=max(c,i-l+1)
print(c)
s=input()
k=int(input())
l=0
d={}
for i in range(len(s)):
    d[s[i]]=d.get(s[i],0)+1
    if len(d)<k:
        i+=1
    elif len(d)==k:
        print(d) 
    elif len(d)>k:
        l+=1 
        if d[s[i]]==0:
            del.d[s[i]]
s=list(map(int,input().split()))
t=int(input())
d={}
for i in range(len(s)):
    need=t-s[i] 
    if need in d:
        print(d[need],i)
    d[s[i]]=i
arr=list(map(int,input().split()))
seen=set()
for i in arr:
    if i in seen:
        print("True") 
        break 
    seen.add(i) 
else:
    print("False")
s=input()
t=input()
d={}
for ch in s:
    d[ch]=d.get(ch,0)+1
for ch in t:
    if ch not in d:
        print("False")
        break 
    d[ch]-=1
    if d[ch]<0:
        print("False")
        break
else:
    print("True")
s=input()
l=0 
c=0 
seen=set()
for i in range(len(s)):
    while s[i] in seen:
        seen.remove(s[l])
        l+=1 
    seen.add(s[i])
    c=max(c,i-l+1)
print(c)
arr=list(map(int,input().split()))
k=int(input())
s=0
m=0
s=sum(arr[:k])
for i in range(k,len(arr)):
    s=s-arr[i-k]+arr[i]
    m=max(m,s)
print(m)
s=input()
k=int(input())
l=0 
d={}
ans=0
for i in range(len(s)):
    d[s[i]]=d.get(s[i],0)+1
    while len(d)>k:
        d[s[l]]-=1 
    if d[s[l]]==0:
        del d[s[l]]
    l+=1 
    ans=max(ans,i-l+1)
print(ans)
s=input()
stack=[] 
for i in s:
    if i=='(':
        stack.append(')')
    elif i=='{':
        stack.append('}')
    elif i=='[':
        stack.append(']')
    else:
        if not stack or stack[-1]!=i:
            print("False")
            break 
        else:
            stack.pop()
else:
    if not stack:
        print("True")
    else:
        print("False")
s=list(map(int,input().split()))
t=int(input())
d={}
for i in range(len(s)):
    need=t-s[i] 
    if need in d:
        print(d[need],i)
    d[s[i]]=i
s=list(map(int,input().split()))
t=int(input()) 
l=0 
r=len(s)-1
while l<r:
    if s[l]+s[r]==t:
        print(l,r)
        break
    elif s[l]+s[r]<t:
        l+=1 
    elif s[l]+s[r]>t:
        r-=1 '''
arr = list(map(int, input().split()))
target = int(input())

l = 0
r = len(arr) - 1 
while l<=r:
    mid=l+(r-l)//2
    if arr[mid]==target:
        print("found")
        break
    elif arr[mid]<target:
        l=mid+1 
    else:
        r=mid-1 
else:
    print(-1)
        

    
        
    
    
    
    
    

        
        
    


        
    '''nums=list(map(int,input().split()))
k=int(input())
d={}
for i in nums:
    d[nums[i]]=d.get(i,0)+1
a=sorted(d.items(),key=lambda x:x[1],reverse=True)
ans=[]
for i in range(k):
    ans.append(a[i][0])
print(ans)
import heapq
nums=list(map(int,input().split()))
k=int(input())
d={}
for i in nums:
    d[i]=d.get(i,0)+1
heap=[]
for key,value in d.items():
    heapq.heappush(heap,(-value,key))
ans=[]
for i in range(k):
    x=heapq.heappop(heap)
    ans.append(x[1])
print(ans)
import heapq
nums=list(map(int,input().split()))
k=int(input())
heap=[]
for i in nums:
    heapq.heappush(heap,-i)
ans=0
for i in range(k):
    x=heapq.heappop(heap)
print(-x)'''
nums=list(map(int,input().split()))
ans=[]

for i in range(len(nums)):
    p=1
    for j in range(len(nums)):
        if i==j:
            continue 
        if i!=j:
            p*=nums[j]
    ans.append(p)
print(ans)
    
'''nums=list(map(int,input().split()))
seen=set()
for i in nums:
    if i in seen:
        print("True")
        break
    seen.add(i)
else:
    print("False")
nums=list(map(int,input().split()))
d={}
for i in nums:
    d[i]=d.get(i,0)+1
for i in nums:
    if d[i]==1:
        print(i)
        break
else:
    print(-1)
n=list(map(int,input().split()))
v=sorted(set(n))
m=1
c=1
for i in range(len(v)-1):
    if v[i+1]==v[i]+1:
        c+=1
    else:
        c=1
    m=max(m,c)
print(m) 
s=input().split()
d={}
for i in s:
    x="".join(sorted(i))
    if x not in d:
        d[x]=[]
    d[x].append(i)
print(list(d.values()))'''
nums=list(map(int,input().split()))
v=sorted(set(nums))
b=[]
for i in range(len(v)):
    l=i+1
    r=len(v)-1
    while l<r:
        s= v[i]+v[l]+v[r]
        if s==0:
            b.append([v[i], v[l], v[r] ])
            l+=1
            r-=1
        elif s<0:
            l+=1
        else:
            r-=1
print(b)
        


    
    
        '''stack=[]
size=int(input())
for i in range(1,size+1): #inserting element
    print("inserting",i)
    stack.append(i)
print("the top of the element is",stack[-1]) #peak ie top element
print("size of stack is ",len(stack))
while len(stack)!=0:
    print("REmoving ",stack.pop())
if len(stack)==0:
    print("stack is empty")
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None 
top=None # stack is empty 
def push(x):
    global top 
    new=Node(x)
    new.next=top 
    top=new 
def pop():
    global top 
    if top==None:
        print("Stcak is underflow")
    else:
        print("removed",top.data)
        top=top.next 
def dis():
    global top 
    temp=top 
    while temp!=None:
        print("num is ",temp.data)
        temp=temp.next
n=int(input())
for i in range(n):
    push(int(input()))
pop()
dis()'
s=input()
stack=[]
for i in s:
    if i=='(':
        stack.append(')')
    elif i=='{':
        stack.append('}')
    elif i=='[':
        stack.append(']')
    else:
        if not stack or stack[-1]!=i:
            break 
        else:
            stack.pop()
else:
    if not stack:
        print("Balanced")
    else:
        print("not balanced")  using if -else
s=input()
pairs = {'(' : ')', '{' : '}', '[' : ']'}
stack = []
flag = True

for ch in s:
    if ch in pairs:
        stack.append(pairs[ch])
    else:
        if not stack or stack[-1] != ch:
            flag = False
            break
        stack.pop()

if flag and not stack:
    print("Balanced")
else:
    print("Not Balanced") # using dixtionatry
s=input()
stack=[]
f=False
for i in s:
    if i!=')':
        stack.append(i)
    else:
        if stack[-1]=='(':
            f=True
            print("dup found")
            break 
        else:
            while stack[-1]!='(':
                stack.pop() 
            stack.pop() 
            
else :
    if f:
        print("no dup")
l=list(map(int,input().split()))
left=[1]*len(l)
right=[1]*len(l)
ans=[]
for i in range(1,len(l)):
    left[i]=left[i-1]*l[i-1]
for i in range(len(l)-2,-1,-1):
    right[i]=right[i+1]*l[i+1]
for i in range(len(l)):
    v=left[i]*right[i]
    ans.append(v)
print(ans)
nums=list(map(int,input().split()))
left=[0]*len(nums)
left[0]=nums[0]
for i in range(1,len(nums)):
    left[i]=left[i-1]+nums[i] 
print(*left)
s=list(map(int,input().split()))
l=[0]*len(s)
r=[0]*len(s)
for i in range(1,len(s)):
    l[i]=l[i-1]+s[i-1]
for i in range(len(s)-2,-1,-1):
    r[i]=r[i+1]+s[i+1]
for i in range(len(s)):
    if l[i]==r[i]:
        print(i)
        break
else:
    print(-1)'''
nums=list(map(int,input().split()))
t=sum(nums)
l=0 
for i in range(len(nums)):
    r=t-l-nums[i]
    if l==r:
        print(i)
        break 
    l+=nums[i] 
else:
    print(-1) 
    
            
            
    
        
            
    '''nums=list(map(int,input().split()))
left=[1]*len(nums)
right=[1]*len(nums)
ans=[]
for i in range(1,len(nums)):
    left[i]=left[i-1]*nums[i-1]
for i in range(len(nums)-2,-1,-1):
    right[i]=right[i+1]*nums[i+1] 
for i in range(len(nums)):
    ans.append(left[i]*right[i])
print(ans)'''
'''for i in range(len(nums)):
        for j in range(i,len(nums)):
            print(nums[i:j+1]) ''' 






